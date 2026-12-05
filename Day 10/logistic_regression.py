
from sklearn.linear_model import LogisticRegression
X = [[20], [30], [40], [50], [60], [70], [80], [90]]
y = [0, 0, 0, 1, 1, 1, 1, 1]
model = LogisticRegression()
model.fit(X, y)
marks = [[35], [55], [75]]
predictions = model.predict(marks)
print("Student Marks and Predictions")
for mark, prediction in zip(marks, predictions):
    if prediction == 1:
        result = "Pass"
    else:
        result = "Fail"
    print(mark[0], "-", result)
