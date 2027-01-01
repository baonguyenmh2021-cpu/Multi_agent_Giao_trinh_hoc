from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

class AskRequest(BaseModel):
    question: str = Field(min_length=1, max_length=2000)

from bai10 import app as graph
def run_agent_app(question: str) -> str:
    return graph.invoke({"question": question})["answer"]

@app.post("/ask")
def ask(req: AskRequest):
    return {"answer": run_agent_app(req.question)}

# Chạy: uvicorn main:app --reload
# Mở http://localhost:8000/docs để thử
