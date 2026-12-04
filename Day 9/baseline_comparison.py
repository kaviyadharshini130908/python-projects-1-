import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split
data = {
    "Hours_Studied": [1, 2, 3, 4, 5, 6, 7, 8],
    "Marks": [35, 40, 50, 55, 65, 70, 80, 90]
}
df = pd.DataFrame(data)
X = df[["Hours_Studied"]]
y = df["Marks"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)
model = LinearRegression()
model.fit(X_train, y_train)
ml_predictions = model.predict(X_test)
baseline_predictions = [y_train.mean()] * len(y_test)
ml_error = mean_absolute_error(y_test, ml_predictions)
baseline_error = mean_absolute_error(y_test, baseline_predictions)
print("Actual Marks:")
print(y_test.values)
print("\nML Model Error:", ml_error)
print("Baseline Error:", baseline_error)
if ml_error < baseline_error:
    print("\nML Model performs better than Baseline!")
else:
    print("\nBaseline performs better than or equal to ML Model.")