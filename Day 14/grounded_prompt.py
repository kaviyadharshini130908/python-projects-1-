
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
env_path = Path(__file__).resolve().parent.parent / "Day 13" / ".env"
load_dotenv(env_path)
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
documents = [
    "Python is used in Artificial Intelligence.",
    "Machine Learning helps computers learn from data."
]
question = input("Enter your question: ")
context = ""
for i, document in enumerate(documents, start=1):
    context += f"\nSource {i}: {document}"
prompt = f"""
Answer the question using ONLY the information below.
If the answer is not available, say:
I don't know based on the provided documents.
Mention the source number in your answer.
Documents:
{context}
Question: {question}
"""
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
)
print("\nGrounded Answer:")
print(response.text)