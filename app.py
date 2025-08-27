import streamlit as st
import pickle

def recommend(movie, num):
    movie_index = movies_df[movies_df['title'] == movie].index[0]
    distances = similarity[movie_index]
    converted_list = [(idx, score.item()) for idx, score in enumerate(distances)]
    sorted_movies = sorted(converted_list, reverse=True, key=lambda x: x[1])[1:num+1]

    recommended_movies = []

    for i in sorted_movies:
        movie_id = i[0]
        recommended_movies.append(movies_df.iloc[i[0]].title)

    return recommended_movies

# Load the pickled data
movies_df = pickle.load(open('./movies.pkl', 'rb'))
movies_list = movies_df['title'].values
similarity = pickle.load(open('./similarity.pkl', 'rb'))

st.title('Movie Recommender System')

selected_movie_name = st.selectbox(
    'Select any movie from the list', movies_list
)

st.write('Enter how many similiar movies you want to see')
num_movies = st.slider("Pick a number: (0 - 10)", 0, 10)

if st.button('Recommend'):
    recommendations = recommend(selected_movie_name, num_movies)

    for i in recommendations:
        st.write(i)