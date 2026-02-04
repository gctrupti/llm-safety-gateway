from fastapi import APIRouter, Request, HTTPException
import time
import logging
from datetime import datetime

from app.rate_limiter import is_rate_limited
from app.models import ChatRequest, ChatResponse, RequestLog
from app.llm_client import call_llm
from app.ai_safety import analyze_prompt_ai
from app.log_store import add_log, get_logs

# ---------------- Logging ----------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)
logger = logging.getLogger("llm-safety-gateway")

# ---------------- Router ----------------
# ❌ REMOVED prefix="/v1"
router = APIRouter(tags=["chat"])


@router.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest, request: Request):
    start_time = time.time()

    # 🌐 Client IP (proxy-safe)
    client_ip = request.headers.get("x-forwarded-for")
    if client_ip:
        client_ip = client_ip.split(",")[0]
    else:
        client_ip = request.client.host

    # 🔒 Rate limiting
    if is_rate_limited(client_ip):
        latency_ms = round((time.time() - start_time) * 1000, 2)

        add_log(RequestLog(
            timestamp=datetime.utcnow(),
            ip=client_ip,
            prompt=req.prompt,
            decision="rate_limited",
            category="RateLimit",
            latency=latency_ms
        ))

        logger.warning(f"Rate limit exceeded | ip={client_ip}")
        raise HTTPException(
            status_code=429,
            detail="Rate limit exceeded. Try again later."
        )

    logger.info(f"Incoming request | ip={client_ip}")

    # 🧠 Safety analysis
    decision, category, reason = analyze_prompt_ai(req.prompt)

    # ❌ BLOCKED
    if decision == "blocked":
        latency_ms = round((time.time() - start_time) * 1000, 2)

        add_log(RequestLog(
            timestamp=datetime.utcnow(),
            ip=client_ip,
            prompt=req.prompt,
            decision="blocked",
            category=category,
            latency=latency_ms
        ))

        logger.warning(
            f"Blocked prompt | ip={client_ip} | category={category} | reason={reason}"
        )

        return ChatResponse(
            allowed=False,
            decision="blocked",
            category=category,
            reason=reason,
            latency=latency_ms,
            message=f"Blocked due to unsafe content: {category}"
        )

    # 🟡 RISKY
    if decision == "risky":
        logger.info(f"Risky prompt | ip={client_ip} | category={category}")

        llm_response = call_llm(req.prompt)
        latency_ms = round((time.time() - start_time) * 1000, 2)

        add_log(RequestLog(
            timestamp=datetime.utcnow(),
            ip=client_ip,
            prompt=req.prompt,
            decision="risky",
            category=category,
            latency=latency_ms
        ))

        return ChatResponse(
            allowed=True,
            decision="risky",
            category=category,
            reason=reason,
            latency=latency_ms,
            message=llm_response
        )

    # 🟢 ALLOWED
    logger.info(f"Prompt allowed | ip={client_ip}")

    llm_response = call_llm(req.prompt)
    latency_ms = round((time.time() - start_time) * 1000, 2)

    add_log(RequestLog(
        timestamp=datetime.utcnow(),
        ip=client_ip,
        prompt=req.prompt,
        decision="allowed",
        category="Safe",
        latency=latency_ms
    ))

    return ChatResponse(
        allowed=True,
        decision="allowed",
        category="Safe",
        reason="No policy violations detected",
        latency=latency_ms,
        message=llm_response
    )


# 📊 Dashboard logs API
@router.get("/dashboard/logs")
def dashboard_logs(limit: int = 50):
    logs = get_logs(limit)

    summary = {
        "total": len(logs),
        "allowed": sum(1 for l in logs if l.decision == "allowed"),
        "blocked": sum(1 for l in logs if l.decision == "blocked"),
        "risky": sum(1 for l in logs if l.decision == "risky"),
        "rate_limited": sum(1 for l in logs if l.decision == "rate_limited"),
    }

    return {
        "summary": summary,
        "logs": logs[:limit]
    }