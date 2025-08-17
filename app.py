import streamlit as st
import pickle
import requests

API_KEY = "19c6f29277dc5e513948c9367507b9dd"

def fetch_poster(movie_id, movie_title):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={"19c6f29277dc5e513948c9367507b9dd"}&language=en-US"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        poster_path = data.get('poster_path')
        if poster_path:
            return f"https://image.tmdb.org/t/p/w500{poster_path}"
    except requests.exceptions.RequestException:
        pass

    search_url = f"https://api.themoviedb.org/3/search/movie?api_key={"19c6f29277dc5e513948c9367507b9dd"}&query={movie_title}"
    try:
        search_response = requests.get(search_url)
        search_response.raise_for_status()
        search_data = search_response.json()
        results = search_data.get('results')
        if results:
            poster_path = results[0].get('poster_path')
            if poster_path:
                return f"https://image.tmdb.org/t/p/w500{poster_path}"
    except requests.exceptions.RequestException:
        pass

    return "https://via.placeholder.com/500x750?text=No+Image"

movies = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
    recommended_movies = []
    recommended_posters = []
    for i in movie_list:
        movie_id = movies.iloc[i[0]].movie_id
        movie_title = movies.iloc[i[0]].title
        recommended_movies.append(movie_title)
        recommended_posters.append(fetch_poster(movie_id, movie_title))
    return recommended_movies, recommended_posters

st.title('🎬 Movie Recommender System')
movies_list = movies['title'].values
selected_movie_name = st.selectbox('Select a movie:', movies_list)

if st.button('Recommend'):
    names, posters = recommend(selected_movie_name)
    cols = st.columns(5)
    for col, name, poster in zip(cols, names, posters):
        with col:
            st.text(name)
            st.image(poster)
