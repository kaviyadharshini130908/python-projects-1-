
import re
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS
text = "Hello!!! I am Learning Natural Language Processing. NLP is VERY interesting!"
print("Original Text:")
print(text)
cleaned_text = text.lower()
cleaned_text = re.sub(r'[^\w\s]', '', cleaned_text)
words = cleaned_text.split()
filtered_words = [
    word for word in words
    if word not in ENGLISH_STOP_WORDS
]
final_text = " ".join(filtered_words)
print("\nCleaned Text:")
print(final_text)
