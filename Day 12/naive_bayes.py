from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
messages = [
    "Win money now",
    "Claim your free prize",
    "Congratulations you won a prize",
    "Hello how are you",
    "Are we meeting today",
    "Let's study together"
]
labels = [
    "Spam",
    "Spam",
    "Spam",
    "Not Spam",
    "Not Spam",
    "Not Spam"
]
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(messages)
model = MultinomialNB()
model.fit(X, labels)
new_message = ["Win a free prize now"]
new_message_vector = vectorizer.transform(new_message)
prediction = model.predict(new_message_vector)
print("Message:", new_message[0])
print("Prediction:", prediction[0])