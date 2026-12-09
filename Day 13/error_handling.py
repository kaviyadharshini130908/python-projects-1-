
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import errors
env_path = Path(__file__).with_name(".env")
load_dotenv(env_path)
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("API key not found. Check Day 13/.env")
client = genai.Client(api_key=api_key)
try:
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents="Explain Python in simple English."
    )
    if response.text:
        print("Gemini Response:")
        print(response.text)
    else:
        print("Empty response received.")
except errors.APIError as error:
    print("Gemini API Error:")
    print(error)
except Exception as error:
    print("Unexpected Error:")
    print(error)
