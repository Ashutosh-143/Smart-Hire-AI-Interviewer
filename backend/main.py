from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import random

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class Answer(BaseModel):
    text: str

questions = [
    "Tell me about yourself.",
    "What are your strengths?",
    "Explain a challenging project you worked on.",
    "How do you handle pressure?",
    "Why should we hire you?"
]

@app.get("/question")
def get_question():
    return {"question": random.choice(questions)}

@app.post("/evaluate")
def evaluate(answer: Answer):
    words = len(answer.text.split())

    fluency = min(10, words // 5)
    confidence = random.randint(6, 9)
    content = random.randint(5, 9)

    overall = round((fluency + confidence + content) / 3, 2)

    return {
        "fluency": fluency,
        "confidence": confidence,
        "content": content,
        "overall_score": overall,
        "feedback": "Good answer. Improve structure and confidence."
    }
