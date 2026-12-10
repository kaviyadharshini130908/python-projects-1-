
import os
import math
from pathlib import Path
from dotenv import load_dotenv
from google import genai
env_path = Path(__file__).resolve().parent.parent / "Day 13" / ".env"
load_dotenv(env_path)
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
documents = [
    "Python is a popular programming language.",
    "Python is used in Artificial Intelligence.",
    "Machine Learning helps computers learn from data.",
    "RAG uses external documents to answer questions."
]
def get_embedding(text):
    result = client.models.embed_content(
        model="gemini-embedding-001",
        contents=text
    )
    return result.embeddings[0].values
def cosine_similarity(v1, v2):
    dot = sum(a * b for a, b in zip(v1, v2))
    mag1 = math.sqrt(sum(a * a for a in v1))
    mag2 = math.sqrt(sum(b * b for b in v2))
    return dot / (mag1 * mag2)
vector_store = []
for document in documents:
    vector = get_embedding(document)
    vector_store.append({
        "text": document,
        "embedding": vector
    })
print("Documents stored successfully!")
question = input("\nEnter your question: ")
question_vector = get_embedding(question)
results = []
for item in vector_store:
    score = cosine_similarity(
        question_vector,
        item["embedding"]
    )
    results.append((item["text"], score))
results.sort(key=lambda x: x[1], reverse=True)
print("\nRetrieved Documents:")
for text, score in results[:2]:
    print(f"\n{text}")
    print(f"Similarity: {score:.4f}")