
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
data = {
    "Study_Hours": [1, 2, 3, 4, 5, 6],
    "Marks": [35, 40, 50, 60, 70, 150]
}
df = pd.DataFrame(data)
print("Data Distribution:")
print(df.describe())
Q1 = df["Marks"].quantile(0.25)
Q3 = df["Marks"].quantile(0.75)
IQR = Q3 - Q1
lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR
outliers = df[
    (df["Marks"] < lower) |
    (df["Marks"] > upper)
]
print("\nOutliers:")
print(outliers)
print("\nCorrelation:")
print(df.corr())
sns.heatmap(df.corr(), annot=True)
plt.title("Correlation Heatmap")
plt.show()
sns.boxplot(data=df, y="Marks")
plt.title("Marks Outlier Detection")
plt.show()
