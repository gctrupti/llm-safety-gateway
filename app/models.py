from pydantic import BaseModel
from datetime import datetime

# ---------------- Chat Models ----------------

class ChatRequest(BaseModel):
    prompt: str


class ChatResponse(BaseModel):
    allowed: bool
    decision: str          # allowed | risky | blocked | rate_limited
    category: str          # Safe | Violence | Sensitive Topic | RateLimit
    reason: str            # Why this decision was made
    latency: float         # ms
    message: str           # LLM response or block message


# ---------------- Dashboard Model ----------------

class RequestLog(BaseModel):
    timestamp: datetime
    ip: str
    prompt: str
    decision: str
    category: str
    latency: float