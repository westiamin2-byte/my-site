
import requests
import sqlite3
import time
import os

BOT_TOKEN = ("1525:ntvp1CTRqmG3gcCbq5tz4XoHjSj9larCWxC")
FLASHGRAM_IP = "https://31.76.29.36:8081/bot"

APP_URL = "https://westiamin2-byte.github.io/my-site/"

API = f"https://31.76.29.36:8081/bot{BOT_TOKEN}/"

db = sqlite3.connect("flashgram.db")
db.execute("""
CREATE TABLE IF NOT EXISTS users (
    user_id TEXT PRIMARY KEY,
    balance INTEGER DEFAULT 0
)
""")
db.commit()

def request(method, data=None):
    try:
        r = requests.post(
            API + method,
            json=data or {},
            timeout=20
        )
        return r.json()
    except Exception as e:
        print("Bağlantı hatası:", e)
        return {}

def send_message(chat_id, text, keyboard=None):
    data = {
        "chat_id": chat_id,
        "text": text
    }
    if keyboard:
        data["reply_markup"] = keyboard
    return request("sendMessage", data)

def main_menu():
    return {
        "keyboard": [
            [{"text": "🎮 Uygulamayı Aç",
              "web_app": {"url": APP_URL}}],
            [{"text": "⭐ Bakiyem"},
             {"text": "➕ Bakiye"}]
        ],
        "resize_keyboard": True
    }

def get_balance(user_id):
    row = db.execute(
        "SELECT balance FROM users WHERE user_id=?",
        (str(user_id),)
    ).fetchone()
    return row[0] if row else 0

def create_user(user_id):
    db.execute(
        "INSERT OR IGNORE INTO users(user_id) VALUES (?)",
        (str(user_id),)
    )
    db.commit()

offset = 0

print("Flashgram bot başlatılıyor...")

while True:
    try:
        updates = request("getUpdates", {
            "offset": offset,
            "timeout": 25
        })

        for update in updates.get("result", []):
            offset = update["update_id"] + 1

            message = update.get("message", {})
            if not message:
                continue

            chat_id = message["chat"]["id"]
            user_id = message["from"]["id"]
            text = message.get("text", "")

            create_user(user_id)

            if text == "/start":
                send_message(
                    chat_id,
                    "Hoş geldin! 🎮\nMini App'e giriş yapabilirsin.",
                    main_menu()
                )

            elif text == "⭐ Bakiyem":
                balance = get_balance(user_id)
                send_message(
                    chat_id,
                    f"Bakiyen: {balance} ⭐",
                    main_menu()
                )

            elif text == "➕ Bakiye":
                send_message(
                    chat_id,
                    "Bakiye sistemi şu anda kapalı.",
                    main_menu()
                )

    except Exception as e:
        print("Hata:", e)
        time.sleep(3)

