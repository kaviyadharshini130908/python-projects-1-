import pandas as pd
data = {
    "Hours_Studied": [1, 2, 3, 4, 5, 6, 7, 8],
    "Marks": [35, 40, 50, 55, 65, 70, 80, 90]
}
df = pd.DataFrame(data)
X = df[["Hours_Studied"]]
y = df["Marks"]
print("Dataset:")
print(df)
print("\nFeatures (X):")
print(X)
print("\nTarget (y):")
print(y)