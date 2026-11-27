import streamlit as st
import pickle
import nltk
import pandas
import sklearn
import joblib

st.title('Movie Recommendation System')

with open("movies.pickle",'rb') as m:
    movies = pickle.load(m)


recommendation_data = joblib.load('similarity.joblib')

top_indices = recommendation_data['indices']
top_scores = recommendation_data['scores']

movie_names = movies['title'].values

def recommend(movie_name):
    movie_index = movies[movies['title'] == movie_name].index[0]
    recommendations = top_indices[movie_index]
    recommended_movies = []
    for i in recommendations:
        if i != movie_index:
            recommended_movies.append(movies.iloc[i].title)
        if len(recommended_movies) == 5:
            break
    return recommended_movies


movie_name = st.selectbox('Select the movie', movie_names)

if st.button('Recommend'):
    movie_list = recommend(movie_name)
    st.write('Recommended movie are:')
    for i in movie_list:
        st.write(i)
    