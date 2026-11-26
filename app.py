import streamlit as st
import pickle
import nltk
import pandas
import sklearn
import joblib

st.title('Movie Recommendation System')

with open("movies.pickle",'rb') as m:
    movies = pickle.load(m)


similarity = joblib.load('similarity.joblib')

movie_names = movies['title'].values

def recommend(movie_name):
    movie_index = movies[movies['title'] == movie_name].index[0]
    recommendations = similarity[movie_index]
    movie_list = sorted(enumerate(recommendations), reverse = True, key = lambda x: x[1])[1:6]
    recommended_movies = []
    for i in movie_list:
        recommended_movies.append(movies.iloc[i[0]].title)
    return recommended_movies

movie_name = st.selectbox('Select the movie', movie_names)

if st.button('Recommend'):
    movie_list = recommend(movie_name)
    st.write('Recommended movie are:')
    for i in movie_list:
        st.write(i)
    