import os
import requests
from flask import Flask, request, jsonify

API_URL = "https://31.76.29.36:8081/bot"
BOT_TOKEN = ("1525:ntvp1CTRqmG3gcCbq5tz4XoHjSj9larCWxC")

APP_URL = "https://westiamin2-byte.github.io/my-site/"

app = Flask(__name__)

@app.route("/")
def home():
    return "Flashgram Mini App Bot aktif!"

@app.route("/start", methods=["POST"])
def start():
    data = request.json or {}
    user_id = data.get("user_id")

    return jsonify({
        "text": "Hoş geldin! Mini uygulamamızı açabilirsin.",
        "button": {
            "text": "UYGULAMAYI AÇ",
            "url": APP_URL
        }
    })

@app.route("/health")
def health():
    return {"status": "online"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
