from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from openai import OpenAI
import os

# OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

app = FastAPI()

# CORS izinleri
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---- Request Model ----
class TarotRequest(BaseModel):
    card: str
    question: str

# ---- Test root ----
@app.get("/")
def home():
    return {"status": "OK", "message": "AI Tarot Backend is Running"}

# ---- AI Tarot Endpoint ----
@app.post("/tarot")
def tarot_reading(req: TarotRequest):
    prompt = f"""
    Sen profesyonel bir tarot yorumcususun.
    Kullanıcı kart olarak: {req.card}
    Sorduğu soru: {req.question}

    1) Kartın genel anlamı
    2) Soruya yönelik yorum
    3) Aşk
    4) Kariyer
    5) Günlük tavsiye

    Her bölümü kısa ama net yaz.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Sen profesyonel bir tarot yorumcususun."},
            {"role": "user", "content": prompt}
        ]
    )

    result = response.choices[0].message.content
    return {"result": result}

