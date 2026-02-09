from fastapi import APIRouter
from app.schemas.request import AskRequest
from app.services.langchain_service import ask_llm

router = APIRouter()

@router.post("/ask")
def ask_question(request: AskRequest):
    answer = ask_llm(request.query)
    return {"answer": answer}
