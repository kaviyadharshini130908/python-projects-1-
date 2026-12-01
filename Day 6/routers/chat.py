
from fastapi import APIRouter
from schemas import ChatRequest, ChatResponse
router = APIRouter()
sessions = {}
@router.post("/chat", response_model=ChatResponse)
def chat(data: ChatRequest):
    if data.session_id not in sessions:
        sessions[data.session_id] = []
    sessions[data.session_id].append(data.message)
    reply = "You said: " + data.message
    sessions[data.session_id].append(reply)
    return {
        "reply": reply,
        "history": sessions[data.session_id]
    }
@router.get("/history/{session_id}")
def get_history(session_id: str):
    if session_id not in sessions:
        return {"history": []}
    return {"history": sessions[session_id]}
@router.delete("/history/{session_id}")
def delete_history(session_id: str):
    if session_id in sessions:
        del sessions[session_id]
    return {"message": "History deleted"}
