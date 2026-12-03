
import pandas as pd
from sklearn.preprocessing import StandardScaler, MinMaxScaler
data = {
    "Department": ["AIML", "CSE", "AIML", "IT"],
    "Age": [20, 21, 22, 23],
    "Marks": [80, 85, 90, 95]
}
df = pd.DataFrame(data)
print("Original Data:")
print(df)
encoded_df = pd.get_dummies(df, columns=["Department"], dtype=int)
print("\nOne-Hot Encoded Data:")
print(encoded_df)
scaler = StandardScaler()
encoded_df[["Age", "Marks"]] = scaler.fit_transform(
    encoded_df[["Age", "Marks"]]
)
print("\nStandard Scaled Data:")
print(encoded_df)
minmax = MinMaxScaler()
scaled_data = minmax.fit_transform(df[["Age", "Marks"]])
print("\nMin-Max Scaled Data:")
print(scaled_data)
