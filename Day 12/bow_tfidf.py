from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
documents = [
    "I love machine learning",
    "Machine learning is interesting",
    "I love Python programming"
]
bow = CountVectorizer()
bow_result = bow.fit_transform(documents)
print("Bag of Words:")
print(bow_result.toarray())
print("Words:", bow.get_feature_names_out())
tfidf = TfidfVectorizer()
tfidf_result = tfidf.fit_transform(documents)
print("\nTF-IDF:")
print(tfidf_result.toarray())
print("Words:", tfidf.get_feature_names_out())