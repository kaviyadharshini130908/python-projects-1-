
from collections import Counter
results = [
    "Not Spam", "Not Spam", "Not Spam",
    "Not Spam", "Not Spam", "Not Spam",
    "Not Spam", "Not Spam", "Not Spam",
    "Spam"
]
class_count = Counter(results)
print("Class Distribution:")
for label, count in class_count.items():
    print(label, ":", count)
if min(class_count.values()) < max(class_count.values()):
    print("Dataset is Imbalanced")
else:
    print("Dataset is Balanced")
