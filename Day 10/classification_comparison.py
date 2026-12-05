
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    ConfusionMatrixDisplay
)
iris = load_iris()
X = iris.data
y = iris.target
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)
models = {
    "Logistic Regression": make_pipeline(
        StandardScaler(),
        LogisticRegression(max_iter=1000)
    ),
    "Decision Tree": DecisionTreeClassifier(random_state=42),
    "Random Forest": RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )
}
results = []
trained_models = {}
for name, model in models.items():
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    trained_models[name] = model
    results.append({
        "Model": name,
        "Accuracy": accuracy_score(y_test, predictions),
        "Precision": precision_score(
            y_test, predictions, average="weighted"
        ),
        "Recall": recall_score(
            y_test, predictions, average="weighted"
        ),
        "F1-score": f1_score(
            y_test, predictions, average="weighted"
        )
    })
comparison = pd.DataFrame(results)
print("\nModel Comparison:")
print(comparison.round(3).to_string(index=False))
best_index = comparison["F1-score"].idxmax()
best_name = comparison.loc[best_index, "Model"]
best_model = trained_models[best_name]
best_predictions = best_model.predict(X_test)
cm = confusion_matrix(y_test, best_predictions)
print("\nBest Model:", best_name)
print("Confusion Matrix:")
print(cm)
display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=iris.target_names
)
display.plot(cmap="Blues")
plt.title("Best Model - Confusion Matrix")
plt.show()
best_f1 = comparison.loc[best_index, "F1-score"]
best_accuracy = comparison.loc[best_index, "Accuracy"]
print("\nWhy this model was selected:")
print("1. It achieved the highest weighted F1-score.")
print("2. Its F1-score balances precision and recall.")
print(f"3. Its accuracy is {best_accuracy:.3f} and F1-score is {best_f1:.3f}.")
