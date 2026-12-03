
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
data = {
    "Student": ["A", "B", "C", "D", "E"],
    "Marks": [60, 75, 80, 65, 90],
    "Hours": [2, 3, 4, 2, 5]
}
df = pd.DataFrame(data)
sns.barplot(data=df, x="Student", y="Marks")
plt.title("Student Marks")
plt.show()
sns.histplot(data=df, x="Marks", bins=5)
plt.title("Marks Distribution")
plt.show()
sns.scatterplot(data=df, x="Hours", y="Marks")
plt.title("Study Hours vs Marks")
plt.show()
