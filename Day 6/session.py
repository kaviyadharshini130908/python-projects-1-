
from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()
sessions = {}
class Message(BaseModel):
    session_id: str
    message: str
@app.post("/chat")
def chat(data: Message):
    if data.session_id not in sessions:
        sessions[data.session_id] = []
    sessions[data.session_id].append(data.message)
    return {
        "session_id": data.session_id,
        "messages": sessions[data.session_id]
    }
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8001)
