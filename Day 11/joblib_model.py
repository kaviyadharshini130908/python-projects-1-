
import joblib
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
iris = load_iris()
X = iris.data
y = iris.target
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
model = Pipeline([
    ("scaler", StandardScaler()),
    ("classifier", LogisticRegression(max_iter=1000))
])
model.fit(X_train, y_train)
joblib.dump(model, "Day 11/iris_model.joblib")
print("Model saved successfully!")
loaded_model = joblib.load("Day 11/iris_model.joblib")
print("Model loaded successfully!")
prediction = loaded_model.predict([X_test[0]])
print("Predicted Class:", iris.target_names[prediction[0]])
print("Actual Class:", iris.target_names[y_test[0]])
