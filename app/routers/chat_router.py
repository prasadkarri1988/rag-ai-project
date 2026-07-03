from fastapi import APIRouter
from app.services.rag_service import ask_question

router = APIRouter()

@router.get("/ask")
def ask(question: str):
    return ask_question(question)