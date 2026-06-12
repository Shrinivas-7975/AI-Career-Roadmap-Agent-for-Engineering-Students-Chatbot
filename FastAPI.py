from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI
import os

app = FastAPI()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class StudentProfile(BaseModel):
    name: str
    branch: str
    year: int
    interests: list[str]
    career_goal: str

@app.post("/generate-roadmap")
async def generate_roadmap(profile: StudentProfile):

    prompt = f"""
    Create a detailed career roadmap for:

    Name: {profile.name}
    Branch: {profile.branch}
    Year: {profile.year}
    Interests: {', '.join(profile.interests)}
    Career Goal: {profile.career_goal}

    Include:
    1. Skills to learn
    2. Timeline
    3. Courses
    4. Projects
    5. Certifications
    6. Interview preparation
    """

    response = client.chat.completions.create(
        model="gpt-5.5",
        messages=[
            {
                "role": "system",
                "content": "You are an expert career mentor for engineering students."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return {
        "roadmap": response.choices[0].message.content
    }