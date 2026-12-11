
from pathlib import Path
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from db import init_db
from schemas import HealthResponse
from routers import chat, predict, history
app = FastAPI(
    title="AI Student Assistant",
    description="RAG Chatbot and ML Prediction API",
    version="1.0.0"
)
@app.on_event("startup")
def startup():
    init_db()
app.include_router(chat.router)
app.include_router(predict.router)
app.include_router(history.router)
@app.get("/health", response_model=HealthResponse)
def health():
    return {
        "status": "healthy",
        "message": "AI Student Assistant is running!"
    }
STATIC_DIR = Path(__file__).resolve().parent / "static"
app.mount(
    "/",
    StaticFiles(directory=str(STATIC_DIR), html=True),
    name="static"
)
