import streamlit as st
import pickle

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 Movie Recommendation System")
st.write("Recommend movies using a Hybrid Recommendation Engine")

# ---------------- LOAD FILES ----------------

movies = pickle.load(open("movie_list.pkl", "rb"))
similarity = pickle.load(open("similarity.pkl", "rb"))

# ---------------- RECOMMEND FUNCTION ----------------

def recommend(movie):

    movie_index = movies[movies["title"] == movie].index[0]

    distance = similarity[movie_index]

    movie_list = sorted(
        list(enumerate(distance)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommendations = []

    for i in movie_list:
        recommendations.append(
            movies.iloc[i[0]].title
        )

    return recommendations


# ---------------- SIDEBAR ----------------

st.sidebar.header("About")

st.sidebar.info(
"""
This Movie Recommendation System uses

• Content-Based Filtering

• Collaborative Filtering

• Cosine Similarity

• TMDB Dataset (5000+ Movies)
"""
)

# ---------------- SELECT MOVIE ----------------

selected_movie = st.selectbox(
    "Select a Movie",
    movies["title"].values
)

# ---------------- BUTTON ----------------

if st.button("Recommend"):

    recommendations = recommend(selected_movie)

    st.subheader("Recommended Movies")

    for movie in recommendations:

        st.success(movie)