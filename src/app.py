import streamlit as st
from recommender import movies, recommend

st.title("Movie Recommendation System")

movie = st.selectbox(
    "Choose a movie",
    movies["title"]
)

if st.button("Recommend"):

    recommendations = recommend(movie)

    for item in recommendations:
        st.write(item)