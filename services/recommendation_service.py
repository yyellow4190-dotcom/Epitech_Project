import json

def load_movies(path):
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def filter_movies(movies, genre, max_runtime, mood):
    """
    추천 우선순위
    1. 장르 + 러닝타임 + 기분 모두 맞는 영화
    2. 장르 + 러닝타임 맞는 영화
    3. 장르만 맞는 영화
    4. 러닝타임만 맞는 영화
    5. 아무 조건이 안 맞으면 전체 영화 중 일부 추천
    """

    exact_matches = [
        movie for movie in movies
        if movie["genre"] == genre
        and movie["runtime"] <= max_runtime
        and mood in movie.get("mood_tags", [])
    ]

    if exact_matches:
        return exact_matches[:3]

    genre_runtime_matches = [
        movie for movie in movies
        if movie["genre"] == genre
        and movie["runtime"] <= max_runtime
    ]

    if genre_runtime_matches:
        return genre_runtime_matches[:3]

    genre_matches = [
        movie for movie in movies
        if movie["genre"] == genre
    ]

    if genre_matches:
        return genre_matches[:3]

    runtime_matches = [
        movie for movie in movies
        if movie["runtime"] <= max_runtime
    ]

    if runtime_matches:
        return runtime_matches[:3]

    return movies[:3]