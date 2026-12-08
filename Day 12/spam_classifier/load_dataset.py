import pandas as pd
data = pd.read_csv(
    "Day 12/spam_classifier/SMSSpamCollection",
    sep="\t",
    header=None,
    names=["label", "message"]
)
print("First 5 SMS Messages:")
print(data.head())
print("\nDataset Shape:")
print(data.shape)
print("\nMessage Counts:")
print(data["label"].value_counts())