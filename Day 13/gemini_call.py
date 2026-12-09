
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types
env_path = Path(__file__).with_name(".env")
load_dotenv(env_path)
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("API key not found. Check Day 13/.env")
client = genai.Client(api_key=api_key)
chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        system_instruction="You are a helpful Python teacher. Explain in simple English."
    )
)
try:
    response1 = chat.send_message("What is Python?")
    print("Question 1: What is Python?")
    print(response1.text)
    response2 = chat.send_message("What are its advantages?")
    print("\nQuestion 2: What are its advantages?")
    print(response2.text)
except Exception as error:
    print("\nGemini is temporarily unavailable.")
    print("Please try again later.")
    print("Error:", error)
