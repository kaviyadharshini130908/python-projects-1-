from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
y_actual = ["Spam", "Spam", "Not Spam", "Not Spam", "Spam"]
y_predicted = ["Spam", "Not Spam", "Not Spam", "Not Spam", "Spam"]
print("Accuracy:", accuracy_score(y_actual, y_predicted))
print("Precision:", precision_score(y_actual, y_predicted, pos_label="Spam"))
print("Recall:", recall_score(y_actual, y_predicted, pos_label="Spam"))
print("F1 Score:", f1_score(y_actual, y_predicted, pos_label="Spam"))
print("\nConfusion Matrix:")
print(confusion_matrix(y_actual, y_predicted, labels=["Spam", "Not Spam"]))