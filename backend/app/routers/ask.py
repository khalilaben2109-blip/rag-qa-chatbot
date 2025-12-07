from fastapi import APIRouter
from pydantic import BaseModel
from app.services.rag import answer_question

router = APIRouter()

class AskRequest(BaseModel):
    question: str

@router.post("/")
def ask_question(payload: AskRequest):
    answer, sources = answer_question(payload.question)
    return {"answer": answer, "sources": sources}
