
import pandas as pd
from sklearn.preprocessing import StandardScaler
data = {
    "Age": [20, 25, 30, 35, 40],
    "Salary": [15000, 25000, 35000, 45000, 55000]
}
df = pd.DataFrame(data)
print("Original Data:")
print(df)
scaler = StandardScaler()
scaled_data = scaler.fit_transform(df)
scaled_df = pd.DataFrame(
    scaled_data,
    columns=df.columns
)
print("\nScaled Data:")
print(scaled_df)
print("\nMean:")
print(scaled_df.mean().round(2))
print("\nStandard Deviation:")
print(scaled_df.std(ddof=0).round(2))
