from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Sample movie data
movies = [
    "Action movie with hero and fight",
    "Romantic love story",
    "Sci-fi space adventure",
    "Comedy movie full of fun",
    "Action thriller with explosions"
]

# TF-IDF
vectorizer = TfidfVectorizer()
matrix = vectorizer.fit_transform(movies)

# Similarity
similarity = cosine_similarity(matrix)

# Recommend similar movies
movie_index = 0  # first movie
scores = list(enumerate(similarity[movie_index]))
scores = sorted(scores, key=lambda x: x[1], reverse=True)

print("Recommendations:")
for i in scores[1:3]:
    print(movies[i[0]])