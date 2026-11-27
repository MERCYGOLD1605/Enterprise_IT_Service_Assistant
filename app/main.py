from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

from app.agent import run_agent


app = FastAPI(
    title="Enterprise IT Service Assistant"
)


class ChatRequest(BaseModel):
    message: str
    history: list = []


# Static files
app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)


# Home page
@app.get("/")
def home():
    return FileResponse(
        "static/index.html"
    )


# Health check
@app.get("/health")
def health():
    return {
        "status": "ok"
    }


# Chat API
@app.post("/api/chat")
def chat_endpoint(request: ChatRequest):

    result = run_agent(
        request.message
    )

    return {
        "answer": result["answer"],
        "trace": result["trace"],
        "steps": len(result["trace"])
    }