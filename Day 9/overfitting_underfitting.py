from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.metrics import mean_squared_error
X = [[1], [2], [3], [4], [5], [6]]
y = [30, 35, 50, 70, 95, 130]
linear_model = LinearRegression()
linear_model.fit(X, y)
linear_predictions = linear_model.predict(X)
poly = PolynomialFeatures(degree=2)
X_poly = poly.fit_transform(X)
poly_model = LinearRegression()
poly_model.fit(X_poly, y)
poly_predictions = poly_model.predict(X_poly)
linear_error = mean_squared_error(y, linear_predictions)
poly_error = mean_squared_error(y, poly_predictions)
print("Linear Model Error:", linear_error)
print("Polynomial Model Error:", poly_error)
print("\nLinear Model Predictions:")
print(linear_predictions)
print("\nPolynomial Model Predictions:")
print(poly_predictions)