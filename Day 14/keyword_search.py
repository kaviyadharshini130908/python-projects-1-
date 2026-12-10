
documents = [
    "Python is a popular programming language.",
    "Python is used in Artificial Intelligence.",
    "Machine Learning is a part of Artificial Intelligence.",
    "RAG uses external documents to answer questions."
]
question = input("Enter your search keyword: ")
print("\nSearch Results:")
found = False
for document in documents:
    if question.lower() in document.lower():
        print(document)
        found = True
if not found:
    print("No matching document found.")