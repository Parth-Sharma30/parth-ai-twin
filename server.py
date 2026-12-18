from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import List, Dict

from content import chat

app = FastAPI()


class ChatRequest(BaseModel):
    message: str
    history: List[Dict[str, str]] = []


@app.get("/")
def read_index():
    return FileResponse("code.html")


@app.post("/api/chat")
def api_chat(req: ChatRequest):
    reply = chat(req.message, req.history)
    return {"reply": reply}
import uvicorn

if __name__ == "__main__":
  uvicorn.run("server:app", host="127.0.0.1", port=8001, reload=True)