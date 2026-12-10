
with open("Day 14/sample.txt", "r", encoding="utf-8") as file:
    text = file.read()
print("Original Document:")
print(text)
sentences = text.split(".")
sentences = [sentence.strip() for sentence in sentences if sentence.strip()]
chunks = []
for i in range(0, len(sentences), 2):
    chunk = ". ".join(sentences[i:i + 2]) + "."
    chunks.append(chunk)
print("\nDocument Chunks:")
for i, chunk in enumerate(chunks, start=1):
    print(f"Chunk {i}: {chunk}")