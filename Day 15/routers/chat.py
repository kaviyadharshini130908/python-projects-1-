
from fastapi import APIRouter, HTTPException
from schemas import ChatRequest, ChatResponse
from services.retriever import retrieve_documents
from services.llm import generate_answer
from db import save_message
router = APIRouter()
@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    try:
        documents = retrieve_documents(request.question)
        result = generate_answer(request.question, documents)
        save_message(
            request.question,
            result["answer"],
            result["sources"]
        )
        return result
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
