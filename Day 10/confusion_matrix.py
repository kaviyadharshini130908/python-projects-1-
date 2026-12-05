
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt
y_actual = [1, 0, 1, 1, 0, 0, 1, 0]
y_predicted = [1, 0, 1, 0, 0, 1, 1, 0]
cm = confusion_matrix(y_actual, y_predicted)
print("Confusion Matrix:")
print(cm)
display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["Fail", "Pass"]
)
display.plot(cmap="Blues")
plt.title("Student Result Confusion Matrix")
plt.show()
