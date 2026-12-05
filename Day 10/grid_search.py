
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import GridSearchCV
X = [[20], [30], [40], [50], [60],
     [70], [80], [90], [25], [65],
     [35], [55], [75], [85], [45], [95]]
y = [0, 0, 0, 1, 1, 1, 1, 1,
     0, 1, 0, 1, 1, 1, 0, 1]
model = DecisionTreeClassifier(random_state=42)
parameters = {
    "max_depth": [1, 2, 3, 4],
    "min_samples_split": [2, 3, 4]
}
grid = GridSearchCV(
    model,
    parameters,
    cv=4,
    scoring="accuracy"
)
grid.fit(X, y)
print("Best Parameters:")
print(grid.best_params_)
print("Best Accuracy:")
print(grid.best_score_)
