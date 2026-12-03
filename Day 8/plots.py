
import matplotlib.pyplot as plt
days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
marks = [60, 75, 80, 65, 90]
plt.plot(days, marks, marker="o")
plt.title("Student Marks - Line Chart")
plt.xlabel("Days")
plt.ylabel("Marks")
plt.show()
plt.bar(days, marks)
plt.title("Student Marks - Bar Chart")
plt.xlabel("Days")
plt.ylabel("Marks")
plt.show()
plt.hist(marks, bins=5)
plt.title("Marks Distribution - Histogram")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()
plt.scatter(days, marks)
plt.title("Student Marks - Scatter Plot")
plt.xlabel("Days")
plt.ylabel("Marks")
plt.show()
