from fastapi import FastAPI
from app.router import router

app = FastAPI(
    title="LLM Safety Gateway",
    description="Lightweight real-time safety layer for LLMs",
    version="1.0"
)

app.include_router(router)

@app.get("/")
def health_check():
    return {"status": "Gateway is running"}