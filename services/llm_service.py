import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

def load_prompt():
    with open("prompts/recommend_prompt.txt", "r", encoding="utf-8") as file:
        return file.read()

def generate_ai_recommendation(movies, mood):
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        return "OpenAI API 키가 설정되지 않았습니다. 프로젝트 폴더에 .env 파일을 만들고 OPENAI_API_KEY를 입력해주세요."

    client = OpenAI(api_key=api_key)

    prompt = load_prompt()

    movie_text = "\n".join([
        f"- {m['title']} / {m['genre']} / {m['runtime']}분 / {m['description']}"
        for m in movies
    ])

    response = client.responses.create(
        model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        instructions=prompt,
        input=f"""
사용자의 기분: {mood}

추천 후보 영화:
{movie_text}

위 영화 중 사용자에게 가장 적합한 영화를 추천하고 이유를 설명해줘.
"""
    )

    return response.output_text
    