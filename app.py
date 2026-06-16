import streamlit as st
from services.recommendation_service import load_movies, filter_movies
from services.llm_service import generate_ai_recommendation

st.set_page_config(page_title="Movie Mood Agent", page_icon="🎬")

st.title("Movie Mood Agent")
st.write("오늘의 기분과 취향에 맞는 영화를 AI가 추천해드립니다.")

movies = load_movies("data/movies.json")

genre = st.selectbox("선호 장르", ["Romance", "Action", "Comedy", "Drama", "Sci-Fi", "Animation"])
mood = st.selectbox("오늘의 기분", ["힐링", "설렘", "통쾌함", "감동", "가볍게 보기"])
max_runtime = st.slider("최대 러닝타임", 80, 180, 130)

if st.button("AI 영화 추천 받기"):
    candidates = filter_movies(movies, genre, max_runtime, mood)

    if not candidates:
        st.warning("조건에 맞는 영화가 없습니다.")
    else:
        st.subheader("추천 영화")
        for movie in candidates:
            st.write(f"### {movie['title']}")
            st.write(f"장르: {movie['genre']} / 러닝타임: {movie['runtime']}분")
            st.write(movie["description"])

        ai_result = generate_ai_recommendation(candidates, mood)

        st.subheader("추천 이유")
        st.write(ai_result)