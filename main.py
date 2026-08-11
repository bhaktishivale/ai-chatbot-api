from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from chatbot import Chatbot

app = FastAPI(title="AI Chatbot with REST API")
chatbot = Chatbot()


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1)


class ChatResponse(BaseModel):
    reply: str


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest) -> ChatResponse:
    try:
        reply = chatbot.chat(request.message)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    return ChatResponse(reply=reply)


@app.get("/history")
def history() -> list[dict[str, str]]:
    return chatbot.get_history()
