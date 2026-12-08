from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
sentences = [
    "I love this product",
    "This is a wonderful experience",
    "I am very happy",
    "I hate this product",
    "This is a terrible experience",
    "I am very disappointed"
]
labels = [
    "Positive",
    "Positive",
    "Positive",
    "Negative",
    "Negative",
    "Negative"
]
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(sentences)
model = MultinomialNB()
model.fit(X, labels)
new_sentence = ["I love this wonderful product"]
new_text = vectorizer.transform(new_sentence)
prediction = model.predict(new_text)
print("Sentence:", new_sentence[0])
print("Sentiment:", prediction[0])