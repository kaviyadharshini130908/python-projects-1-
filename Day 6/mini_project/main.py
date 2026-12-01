
from pathlib import Path
import os
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers.chat import router as chat_router
from routers.students import router as student_router
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")
app_name = os.getenv("APP_NAME", "API")
app_version = os.getenv("APP_VERSION", "1.0")
debug = os.getenv("DEBUG", "False").lower() == "true"
app = FastAPI(
    title=app_name,
    version=app_version,
    debug=debug
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)
app.include_router(chat_router)
app.include_router(student_router)
@app.get("/")
def home():
    return {"message": "API is running"}
