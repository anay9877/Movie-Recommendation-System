import streamlit as st
import pickle
import pandas as pd
# from sklearn.feature_extraction.text import CountVectorizer

def Recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    movie_index_list = sorted(list(enumerate(similarity[movie_index])), reverse=True, key=lambda x:x[1])[1:6]
    movies_list = []
    for i in movie_index_list:
        movies_list.append(movies['title'].iloc[i[0]])
    return movies_list

movies_dict = pickle.load(open('movie_dict.pkl', 'rb'))
similarity = pickle.load(open('similarity_movies.pkl', 'rb'))
# print(similarity)
# print(type(movies_dict))
# print(movies_dict)
movies = pd.DataFrame(movies_dict)

st.title("Movie Recommender System")

selected_movie_name = st.selectbox(
    'Give a movie and we give it\'s suggestion!',
    movies['title'].values
)

if st.button('Recommend'):
    movies_list = Recommend(selected_movie_name)
    for i in movies_list:
        st.write(i)