
from pathlib import Path
import os
import re
import numpy as np
from dotenv import load_dotenv
from google import genai
ROOT = Path(__file__).resolve().parents[2]
DOCUMENTS_PATH = ROOT / "Day 14" / "documents"
load_dotenv(ROOT / "Day 13" / ".env")
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
def create_chunks(text, filename):
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    chunks = []
    for i in range(0, len(sentences), 2):
        chunk = " ".join(sentences[i:i + 2])
        if chunk:
            chunks.append({
                "text": chunk,
                "source": filename
            })
    return chunks
def get_embedding(text):
    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents=text
    )
    return response.embeddings[0].values
def cosine_similarity(a, b):
    a = np.array(a)
    b = np.array(b)
    return float(
        np.dot(a, b) /
        (np.linalg.norm(a) * np.linalg.norm(b))
    )
def load_documents():
    all_chunks = []
    for file_path in DOCUMENTS_PATH.glob("*.txt"):
        text = file_path.read_text(encoding="utf-8")
        all_chunks.extend(create_chunks(text, file_path.name))

    for chunk in all_chunks:
        chunk["embedding"] = get_embedding(chunk["text"])
    return all_chunks
DOCUMENT_STORE = load_documents()
def retrieve_documents(question, top_k=3):
    question_embedding = get_embedding(question)
    results = []
    for chunk in DOCUMENT_STORE:
        score = cosine_similarity(
            question_embedding,
            chunk["embedding"]
        )
        results.append({
            "text": chunk["text"],
            "source": chunk["source"],
            "score": score
        })
    results.sort(key=lambda item: item["score"], reverse=True)
    matches = [
        item for item in results[:top_k]
        if item["score"] >= 0.40
    ]
    return matches
