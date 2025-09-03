
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="LLM Assistant")

class ChatRequest(BaseModel):
    query: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/chat")
def chat(req: ChatRequest):
    # Placeholder: normally retrieval + LLM
    return {"answer": f"Echo: {req.query}", "sources": ["sample.txt"]}
