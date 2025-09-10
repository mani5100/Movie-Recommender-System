import pandas as pd
import pickle
import streamlit as st
import requests
from dotenv import load_dotenv
load_dotenv()
import os
st.title("Movie Recommender System")
movies_dict=pickle.load(open('movies_dict.pkl','rb'))
similarity=pickle.load(open('similarity.pkl','rb'))
movies_pd=pd.DataFrame(movies_dict)


def fetch_poster(movie_id):
    url=f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={os.getenv('TMDB_API_KEY')}&language=en-US"
    data=requests.get(url=url).json()
    complete_path="https://image.tmdb.org/t/p/w500"+data['poster_path']
    return complete_path


def recommend(movie):
    recommended_movies=[]
    recommended_movies_id=[]
    movies_list=sorted(list(enumerate(similarity[movies_pd[movies_pd['title']==movie].index[0]])),key=(lambda x:x[1]),reverse=True)[1:6]
    for i in movies_list:
        recommended_movies.append(movies_pd.title.iloc[i[0]])
        recommended_movies_id.append(movies_pd.movie_id.iloc[i[0]])
    return recommended_movies,recommended_movies_id


    
selected_movie=st.selectbox(
    "Select a Movie",
    movies_pd['title'].values
)

if st.button("Recommend"):
    recommended_movies, recommended_movies_ids = recommend(selected_movie)

    # Display in 5 equal columns
    cols = st.columns(5)

    for idx, col in enumerate(cols):
        with col:
            st.image(fetch_poster(recommended_movies_ids[idx]))
            st.text(recommended_movies[idx])