import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer # type: ignore
from sklearn.metrics.pairwise import cosine_similarity # type: ignore
from sklearn.neighbors import NearestNeighbors # type: ignore

# Load dataset
books = pd.read_csv("books.csv")

# Drop essential NaNs and fill others
books = books.dropna(subset=["title", "authors", "average_rating"])
books = books.fillna({
    'original_title': '',
    'language_code': '',
    'original_publication_year': 0,
    'ratings_count': 0,
    'work_ratings_count': 0,
    'work_text_reviews_count': 0,
    'ratings_1': 0,
    'ratings_2': 0,
    'ratings_3': 0,
    'ratings_4': 0,
    'ratings_5': 0
})

# Combine key features into a single string
def combine_features(row):
    return f"{row['title']} {row['authors']} {row['original_title']} {row['language_code']} " \
           f"{row['average_rating']} {row['ratings_count']} {row['ratings_1']} {row['ratings_2']} " \
           f"{row['ratings_3']} {row['ratings_4']} {row['ratings_5']} {row['original_publication_year']}"

books['combined'] = books.apply(combine_features, axis=1)

# Create TF-IDF matrix with limited features to prevent memory overflow
tfidf = TfidfVectorizer(stop_words='english', max_features=500)
tfidf_matrix = tfidf.fit_transform(books['combined'])

# Fit NearestNeighbors model (cosine similarity = 1 - cosine distance)
model = NearestNeighbors(metric='cosine', algorithm='brute')
model.fit(tfidf_matrix)

# Index for fast lookup
indices = pd.Series(books.index, index=books['title'].str.lower()).drop_duplicates()

# Recommendation function
def recommend_books(title, num_recommendations=5):
    title = title.lower().strip()
    if title not in indices:
        return []
    idx = indices[title]
    distances, indices_list = model.kneighbors(tfidf_matrix[idx], n_neighbors=num_recommendations + 1)
    recommended_indices = indices_list[0][1:]  # Skip the first (same book)
    return books.iloc[recommended_indices][['title', 'authors', 'image_url']].to_dict(orient='records')
