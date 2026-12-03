
import pandas as pd
data = {
    "Name": ["Anu", "Bala", "Kaviya", "Ravi"],
    "Age": [20, 21, 20, 22],
    "Department": ["AIML", "CSE", "AIML", "IT"],
    "Marks": [85, 78, 90, 72],
    "Grade": ["A", "B", "A", "B"]
}
df = pd.DataFrame(data)
print("Dataset:")
print(df)
print("\nNumerical Features:")
print(df.select_dtypes(include="number").columns.tolist())
print("\nCategorical Features:")
print(df.select_dtypes(include="object").columns.tolist())
