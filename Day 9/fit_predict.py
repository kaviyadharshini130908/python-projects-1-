import pandas as pd
from sklearn.linear_model import LinearRegression
data = {
    "Hours_Studied": [1, 2, 3, 4, 5, 6, 7, 8],
    "Marks": [35, 40, 50, 55, 65, 70, 80, 90]
}
df = pd.DataFrame(data)
X = df[["Hours_Studied"]]
y = df["Marks"]
model = LinearRegression()
model.fit(X, y)
print("Model training completed!")
new_student = pd.DataFrame({"Hours_Studied": [9]})
prediction = model.predict(new_student)
print("Study Hours:", 9)
print("Predicted Marks:", prediction[0])