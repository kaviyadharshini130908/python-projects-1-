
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
config = types.GenerateContentConfig(
    system_instruction="""
    You are a responsible AI assistant.
    1. Give safe and helpful answers.
    2. Protect personal information.
    3. Do not invent facts.
    4. If you do not know an answer, clearly say so.
    """
)
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explain why privacy is important in AI.",
    config=config
)
print("Responsible AI Response:")
print(response.text)
