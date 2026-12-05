
from sklearn.neighbors import KNeighborsClassifier
X = [[20], [30], [40], [50], [60], [70], [80], [90]]
y = [0, 0, 0, 1, 1, 1, 1, 1]
model = KNeighborsClassifier(n_neighbors=3)
model.fit(X, y)
marks = [[35], [55], [75]]
predictions = model.predict(marks)
print("KNN Predictions:")
for mark, prediction in zip(marks, predictions):
    result = "Pass" if prediction == 1 else "Fail"
    print(mark[0], "-", result)
