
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
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="""
    Explain Machine Learning.
    Instructions:
    1. Use simple English.
    2. Give exactly 3 points.
    3. Include one real-world example.
    4. Keep the answer short.
    """,
    config=types.GenerateContentConfig(
        temperature=0.5,
        max_output_tokens=300
    )
)
print("Prompt Engineering Response:")
print(response.text)
