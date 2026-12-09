
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
env_path = Path(__file__).with_name(".env")
load_dotenv(env_path)
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("API key not found. Check Day 13/.env")
client = genai.Client(api_key=api_key)
response = client.models.generate_content_stream(
    model="gemini-3.5-flash-lite",
    contents="Explain Artificial Intelligence in simple English."
)
print("Gemini Streaming Response:\n")
for chunk in response:
    if chunk.text:
        print(chunk.text, end="", flush=True)
print()
