import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

movies = pd.read_csv('data/movies.csv')
movies['genres'] = movies['genres'].str.replace('|', ' ')

vectorizer = TfidfVectorizer()
genre_matrix = vectorizer.fit_transform(movies['genres'])

similarity = cosine_similarity(genre_matrix)

def recommend(movie_title):
    if movie_title not in movies['title'].values:
        return "Movie not found."
    
    idx = movies[movies['title'] == movie_title].index[0]
    scores = list(enumerate(similarity[idx]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    recommendations = []

    for i, score in scores[1:6]:
        recommendations.append(movies['title'].iloc[i])

    return recommendations


# test
if __name__ == "__main__":
    movie_title = "Toy Story (1995)"
    print(f"\nRecommendations for '{movie_title}':\n")

    for movie in recommend(movie_title):
        print("-", movie)