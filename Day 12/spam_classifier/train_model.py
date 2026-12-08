import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.metrics import precision_score, recall_score, accuracy_score
data = pd.read_csv(
    "Day 12/spam_classifier/SMSSpamCollection",
    sep="\t",
    header=None,
    names=["label", "message"]
)
X = data["message"]
y = data["label"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", MultinomialNB())
])
model.fit(X_train, y_train)
predictions = model.predict(X_test)
print("Model: TF-IDF + Naive Bayes")
print("Accuracy:", round(accuracy_score(y_test, predictions), 3))
print("Precision:", round(precision_score(y_test, predictions, pos_label="spam"), 3))
print("Recall:", round(recall_score(y_test, predictions, pos_label="spam"), 3))
joblib.dump(model, "Day 12/spam_classifier/spam_model.joblib")
print("\nModel saved successfully!")