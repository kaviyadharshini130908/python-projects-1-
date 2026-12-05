
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
X = [[20], [30], [40], [50], [60], [70], [80], [90]]
y = [0, 0, 0, 1, 1, 1, 1, 1]
decision_model = DecisionTreeClassifier(random_state=42)
forest_model = RandomForestClassifier(n_estimators=100, random_state=42)
decision_model.fit(X, y)
forest_model.fit(X, y)
marks = [[35], [55], [75]]
decision_predictions = decision_model.predict(marks)
forest_predictions = forest_model.predict(marks)
print("Decision Tree Predictions:")
for mark, prediction in zip(marks, decision_predictions):
    result = "Pass" if prediction == 1 else "Fail"
    print(mark[0], "-", result)
print("\nRandom Forest Predictions:")
for mark, prediction in zip(marks, forest_predictions):
    result = "Pass" if prediction == 1 else "Fail"
    print(mark[0], "-", result)
