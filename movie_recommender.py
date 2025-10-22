import pandas as pd
from sklearn.preprocessing import MultiLabelBinarizer
from sklearn.metrics.pairwise import cosine_similarity
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load and Clean the Data

def load_movies():

    # Load dataset (make sure 'IMDb.csv' is in the same folder)
    movies = pd.read_csv("imdb_top_1000.csv")
    
    # Convert ratings to numeric, remove invalid entries
    movies['IMDB_Rating'] = pd.to_numeric(movies['IMDB_Rating'], errors='coerce')
    movies = movies.dropna(subset=['IMDB_Rating'])
    
    # Take the first genre if a movie has multiple
    movies['Primary_Genre'] = movies['Genre'].str.split(',').str[0]
    
    # Split all genres into a list for one-hot encoding
    movies['Genres_List'] = movies['Genre'].str.split(',')
    
    return movies

movies = load_movies()

# 2. Visualizations
st.write("## 📊 Explore Movie Ratings")

# Make plots look nicer
sns.set_style("whitegrid")

# Histogram of ratings
st.write("### Distribution of IMDB Ratings")
plt.figure(figsize=(8,4))
sns.histplot(movies['IMDB_Rating'], bins=10, kde=True, color='royalblue')
plt.xlabel("Rating")
plt.ylabel("Number of Movies")
plt.title("How movie ratings are spread")
st.pyplot(plt)

# Boxplot of ratings by genre
st.write("### Ratings by Genre")
plt.figure(figsize=(12,5))
sns.boxplot(x='Primary_Genre', y='IMDB_Rating', data=movies,
            palette='Set2', showfliers=False)
plt.xticks(rotation=45)
plt.ylim(0, 10)
plt.xlabel("Genre")
plt.ylabel("Rating")
plt.title("Movie Ratings Across Genres")
st.pyplot(plt)

# 3. Prepare Genre Features for Recommendations
# One-hot encode genres so we can compare movies
mlb = MultiLabelBinarizer()
genre_encoded = mlb.fit_transform(movies['Genres_List'])
genre_df = pd.DataFrame(genre_encoded, columns=mlb.classes_, index=movies.index)

# 4. Compute Cosine Similarity
cosine_sim = cosine_similarity(genre_df, genre_df)
cosine_sim_df = pd.DataFrame(cosine_sim, index=movies['Series_Title'], columns=movies['Series_Title'])

# 5. Recommendation Function

def recommend(movie_name, n=5):
    """
    Given a movie title, return top n most similar movies based on genre.
    """
    if movie_name not in cosine_sim_df.columns:
        return ["Oops! Movie not found. Check spelling."]
    
    sim_scores = cosine_sim_df[movie_name].sort_values(ascending=False).drop(movie_name)
    return sim_scores.head(n).index.tolist()

# 6. Streamlit Interface

st.write("## 🎯 Movie Recommendations")
st.write("Type a movie you like, and I’ll suggest 5 similar ones for you!")

movie_input = st.text_input("Enter a movie title:")

if movie_input:
    recommendations = recommend(movie_input, 5)
    if recommendations[0].startswith("Oops"):
        st.write(recommendations[0])
        # Optional: show first 5 movie titles as hint
        st.write("Here are some movies you can try:", movies['Series_Title'].head(5).tolist())
    else:
        st.write("You might like these movies:")
        for i, rec in enumerate(recommendations, 1):
            st.write(f"{i}. {rec}")
