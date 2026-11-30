
from fastapi import FastAPI
from routers.students import router as student_router
from pydantic import BaseModel
app = FastAPI()
app.include_router(student_router)
@app.get("/")
def home():
    return {"message": "Hello World"}
@app.get("/search")
def search_student(name: str = "Mythili"):
    return {"search_name": name}
class ChatRequest(BaseModel):
    message: str
chat_replies = {
    "hello": "Hello! Welcome.",
    "hi": "Hi! How are you?",
    "python": "Python is a programming language.",
    "help": "I can answer simple questions.",
    "bye": "Goodbye!"
}
@app.post("/chat")
def chat(request: ChatRequest):
    message = request.message.strip().lower()
    if message == "":
        return {"reply": "Please enter a message."}
    words = message.split()
    for keyword, reply in chat_replies.items():
        if keyword in words:
            return {"reply": reply}
    return {"reply": "Sorry, I don't understand."}
@app.get("/health")
def health_check():
    return {"status": "healthy"}
