from fastapi import APIRouter
from app.models import ChatRequest, ChatResponse
from app.safety import is_prompt_safe
from app.llm_client import call_llm

router = APIRouter(prefix="/v1")

@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    if not is_prompt_safe(request.prompt):
        return ChatResponse(
            allowed=False,
            message="Prompt blocked due to safety policy"
        )

    llm_response = call_llm(request.prompt)

    return ChatResponse(
        allowed=True,
        message=llm_response
    )