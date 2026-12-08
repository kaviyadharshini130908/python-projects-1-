from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
messages = [
    "Win money now",
    "Claim your free prize",
    "Congratulations you won",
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
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(messages)
model = LogisticRegression()
model.fit(X, labels)
new_message = ["Congratulations you won a prize"]
new_message_vector = vectorizer.transform(new_message)
prediction = model.predict(new_message_vector)
print("Message:", new_message[0])
print("Prediction:", prediction[0])