
documents = [
    "Python is a programming language.",
    "RAG stands for Retrieval-Augmented Generation.",
    "Machine Learning helps computers learn from data."
]
print("RAG WORKFLOW")
print("\n1. Documents:")
for document in documents:
    print(document)
print("\n2. Chunks:")
chunks = documents
for chunk in chunks:
    print(chunk)
print("\n3. Retrieve:")
question = "What is RAG?"
retrieved = []
for chunk in chunks:
    if "RAG" in chunk:
        retrieved.append(chunk)
print(retrieved)
print("\n4. Prompt:")
prompt = f"""
Answer the question using this information:
{retrieved}
Question: {question}
"""
print(prompt)
print("\n5. Answer:")
print("RAG stands for Retrieval-Augmented Generation.")