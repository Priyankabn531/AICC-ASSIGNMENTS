import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer

# Dataset
sentences = [
    "I love this movie",
    "This movie is terrible",
    "Amazing acting",
    "Worst film ever"
]

# -----------------------
# 1. Bag of Words (BoW)
# -----------------------
bow = CountVectorizer()
bow_matrix = bow.fit_transform(sentences)

print("Bag of Words Vocabulary:")
print(bow.get_feature_names_out())

print("\nBoW Matrix:")
print(bow_matrix.toarray())

# Convert to DataFrame
bow_df = pd.DataFrame(bow_matrix.toarray(), columns=bow.get_feature_names_out())
print("\nBoW DataFrame:")
print(bow_df)

# -----------------------
# 2. TF-IDF
# -----------------------
tfidf = TfidfVectorizer()
tfidf_matrix = tfidf.fit_transform(sentences)

print("\nTF-IDF Vocabulary:")
print(tfidf.get_feature_names_out())

print("\nTF-IDF Matrix:")
print(tfidf_matrix.toarray())

# Convert to DataFrame
tfidf_df = pd.DataFrame(tfidf_matrix.toarray(), columns=tfidf.get_feature_names_out())
print("\nTF-IDF DataFrame:")
print(tfidf_df)
