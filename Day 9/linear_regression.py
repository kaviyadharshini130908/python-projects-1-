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
predictions = model.predict(X)
print("Actual Marks:")
print(y.values)
print("\nPredicted Marks:")
print(predictions)
print("\nSlope:", model.coef_[0])
print("Intercept:", model.intercept_)