import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
df = pd.read_csv("dataset.csv")

# Combine text features
df["combined"] = df["category"] + " " + df["level"] + " " + df["description"]

# Vectorization
vectorizer = TfidfVectorizer(stop_words="english")
tfidf_matrix = vectorizer.fit_transform(df["combined"])

def recommend(goal, level, top_n=5):
    user_input = goal + " " + level
    user_vector = vectorizer.transform([user_input])

    similarity_scores = cosine_similarity(user_vector, tfidf_matrix)
    indices = similarity_scores.argsort()[0][-top_n:][::-1]

    results = []
    for i in indices:
        results.append((df.iloc[i]["title"], df.iloc[i]["link"]))

    return results
