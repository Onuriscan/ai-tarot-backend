from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

# OpenAI API anahtarını Render ortam değişkenlerinden alıyoruz
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")

@app.route("/tarot", methods=["POST"])
def tarot():
    data = request.get_json()
    card = data.get("card")
    question = data.get("question", "")

    prompt = f"""
    Sen deneyimli bir tarot yorumcususun.
    Kullanıcı kart çekti: {card}.
    Soru: {question}

    Bana 4 başlık halinde tarot yorumu ver:
    1. Kartın Anlamı
    2. Günün Enerjisi
    3. Aşk Yorumu
    4. Tavsiye
    """

    # OpenAI API'ye istek gönderiyoruz
    response = requests.post(
        "https://api.openai.com/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {OPENAI_API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "gpt-4o-mini",
            "messages": [{"role": "user", "content": prompt}]
        }
    )

    ai_text = response.json()["choices"][0]["message"]["content"]
    return jsonify({"result": ai_text})
