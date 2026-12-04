import pandas as pd
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
data = {
    "Hours_Studied": [1, 2, 3, 4, 5, 6],
    "Marks": [30, 35, 50, 70, 95, 130]
}
df = pd.DataFrame(data)
X = df[["Hours_Studied"]]
y = df["Marks"]
poly = PolynomialFeatures(degree=2)
X_poly = poly.fit_transform(X)
model = LinearRegression()
model.fit(X_poly, y)
prediction = model.predict(poly.transform(pd.DataFrame({
    "Hours_Studied": [7]
})))
print("Polynomial Regression")
print("Study Hours: 7")
print("Predicted Marks:", prediction[0])