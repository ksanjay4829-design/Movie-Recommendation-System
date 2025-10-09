import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
movies = pd.read_csv('movies.csv')

# Combine selected features into a single string
movies['combined_features'] = movies['genres'] + ' ' + movies['keywords'] + ' ' + movies['cast'] + ' ' + movies['director']

# Convert text to feature vectors
cv = CountVectorizer()
count_matrix = cv.fit_transform(movies['combined_features'])

# Compute the cosine similarity
cosine_sim = cosine_similarity(count_matrix)

def recommend(movie_title):
    try:
        idx = movies[movies.title.str.lower() == movie_title.lower()].index[0]
        sim_scores = list(enumerate(cosine_sim[idx]))
        sorted_movies = sorted(sim_scores, key=lambda x: x[1], reverse=True)[1:6]
        print(f"\nTop 5 movies similar to '{movie_title}':\n")
        for i, s in sorted_movies:
            print(movies.iloc[i].title)
    except:
        print("Movie not found in database.")

if __name__ == "__main__":
    print("🎬 Welcome to the Movie Recommendation System 🎥")
    user_input = input("Enter a movie name: ")
    recommend(user_input)
