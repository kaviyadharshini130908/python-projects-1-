
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score
data = {
    "Hours_Studied": [
        1, 2, 3, 4, 5, 6, 7, 8, 2, 3,
        4, 5, 6, 7, 8, 9, 1, 3, 5, 7
    ],
    "Attendance": [
        60, 65, 70, 75, 80, 85, 90, 95, 65, 70,
        75, 80, 85, 90, 95, 98, 55, 68, 82, 92
    ],
    "Final_Score": [
        30, 35, 42, 48, 55, 62, 70, 85, 36, 43,
        50, 58, 65, 74, 88, 95, 25, 40, 60, 78
    ]
}
df = pd.DataFrame(data)
print("Dataset:")
print(df)
X = df[["Hours_Studied", "Attendance"]]
y = df["Final_Score"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)
model = LinearRegression()
model.fit(X_train, y_train)
predictions = model.predict(X_test)
mae = mean_absolute_error(y_test, predictions)
mse = mean_squared_error(y_test, predictions)
rmse = mse ** 0.5
r2 = r2_score(y_test, predictions)
print("\nModel Evaluation:")
print("MAE:", mae)
print("RMSE:", rmse)
print("R-squared:", r2)
baseline_predictions = [y_train.mean()] * len(y_test)
baseline_mae = mean_absolute_error(
    y_test, baseline_predictions
)
baseline_rmse = mean_squared_error(
    y_test, baseline_predictions
) ** 0.5
print("\nBaseline Evaluation:")
print("Baseline MAE:", baseline_mae)
print("Baseline RMSE:", baseline_rmse)
print("\nModel Comparison:")
if mae < baseline_mae:
    print("Regression Model performs better than Baseline.")
else:
    print("Baseline performs better than or equal to Regression Model.")
plt.scatter(y_test, predictions)
plt.xlabel("Actual Final Score")
plt.ylabel("Predicted Final Score")
plt.title("Actual vs Predicted Student Scores")
minimum = min(y_test.min(), predictions.min())
maximum = max(y_test.max(), predictions.max())
plt.plot(
    [minimum, maximum],
    [minimum, maximum],
    linestyle="--"
)
plt.show()
