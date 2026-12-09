
import os
import sqlite3
from pathlib import Path
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import StreamingResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from google import genai
from google.genai import types
env_path = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(env_path)
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key) if api_key else None
DB_PATH = Path(__file__).resolve().parent / "notes.db"

app = FastAPI(title="LLM Chat Application")
app.mount(
    "/static",
    StaticFiles(directory=Path(__file__).with_name("static")),
    name="static"
)
class ChatInput(BaseModel):
    message: str = Field(min_length=1, max_length=2000)
def init_db():
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            role TEXT NOT NULL,
            content TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()
def save_message(role, content):
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO messages (role, content) VALUES (?, ?)",
        (role, content)
    )

    connection.commit()
    connection.close()
def get_history():
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT role, content FROM messages
        ORDER BY id DESC LIMIT 10
    """)

    rows = cursor.fetchall()
    connection.close()

    rows.reverse()

    history = []

    for role, content in rows:
        gemini_role = "model" if role == "assistant" else "user"

        history.append({
            "role": gemini_role,
            "parts": [{"text": content}]
        })

    return history
def fallback_reply(message):
    text = message.lower()

    if "hello" in text or "hi" in text:
        return "Hello! How can I help you?"

    elif "python" in text:
        return "Python is a beginner-friendly programming language."

    elif "ai" in text:
        return "AI helps computers perform tasks that normally require human intelligence."

    else:
        return "I am currently using rule-based replies. Please configure the Gemini API key for AI responses."

SYSTEM_PROMPT = """
You are a helpful AI assistant.
Answer in simple English.
Be safe and respectful.
Do not invent facts.
If you do not know something, say so.
"""
init_db()
@app.get("/", response_class=HTMLResponse)
def home():
    html_file = Path(__file__).with_name("static") / "index.html"
    return html_file.read_text(encoding="utf-8")
@app.post("/chat")
def chat(data: ChatInput):

    save_message("user", data.message)
    history = get_history()

    mode = "Rule-based fallback"

    if client is None:
        reply = fallback_reply(data.message)

    else:
        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=history,
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_PROMPT
                )
            )

            reply = response.text or fallback_reply(data.message)

            if response.text:
                mode = "Gemini AI"

        except Exception:
            reply = fallback_reply(data.message)

    save_message("assistant", reply)

    return {
        "user_message": data.message,
        "reply": reply,
        "mode": mode
    }


# Streaming chat endpoint
@app.post("/chat/stream")
def chat_stream(data: ChatInput):

    save_message("user", data.message)
    history = get_history()

    def generate():

        if client is None:
            reply = fallback_reply(data.message)
            yield reply
            save_message("assistant", reply)
            return

        full_reply = ""

        try:
            response = client.models.generate_content_stream(
                model="gemini-3.5-flash-lite",
                contents=history,
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_PROMPT
                )
            )

            for chunk in response:
                if chunk.text:
                    full_reply += chunk.text
                    yield chunk.text

            if not full_reply:
                full_reply = fallback_reply(data.message)
                yield full_reply

        except Exception:
            if not full_reply:
                full_reply = fallback_reply(data.message)
                yield full_reply

        save_message("assistant", full_reply)

    return StreamingResponse(
        generate(),
        media_type="text/plain"
    )
