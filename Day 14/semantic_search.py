
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
import math
env_path = Path(__file__).resolve().parent.parent / "Day 13" / ".env"
load_dotenv(env_path)
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)
documents = [
    "Python is a popular programming language.",
    "Python is used in Artificial Intelligence.",
    "Machine Learning is a part of Artificial Intelligence.",
    "RAG uses external documents to answer questions."
]
question = input("Enter your question: ")
def get_embedding(text):
    result = client.models.embed_content(
        model="gemini-embedding-001",
        contents=text
    )
    return result.embeddings[0].values
def cosine_similarity(vector1, vector2):
    dot_product = sum(a * b for a, b in zip(vector1, vector2))
    magnitude1 = math.sqrt(sum(a * a for a in vector1))
    magnitude2 = math.sqrt(sum(b * b for b in vector2))
    return dot_product / (magnitude1 * magnitude2)
question_embedding = get_embedding(question)
print("\nSemantic Search Results:")
results = []
for document in documents:
    document_embedding = get_embedding(document)
    similarity = cosine_similarity(
        question_embedding,
        document_embedding
    )

    results.append((document, similarity))
results.sort(key=lambda item: item[1], reverse=True)
for document, score in results:
    print(f"\nDocument: {document}")
    print(f"Similarity: {score:.4f}")