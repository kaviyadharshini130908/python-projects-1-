
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import cross_val_score
X = [[20], [30], [40], [50], [60],
     [70], [80], [90], [25], [65]]
y = [0, 0, 0, 1, 1, 1, 1, 1, 0, 1]
model = DecisionTreeClassifier(random_state=42)
scores = cross_val_score(model, X, y, cv=5)
print("Cross-validation Scores:")
print(scores)
print("Average Accuracy:", scores.mean())
