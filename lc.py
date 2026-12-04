import requests
import sqlite3
import os

BOT_TOKEN = ("1525:ntvp1CTRqmG3gcCbq5tz4XoHjSj9larCWxC")
FLASHGRAM_IP = "https://31.76.29.36:8081/bot"

APP_URL = "https://westiamin2-byte.github.io/my-site/"

db = sqlite3.connect("bot.db")
db.execute("""
CREATE TABLE IF NOT EXISTS balances (
    user_id TEXT PRIMARY KEY,
    balance INTEGER DEFAULT 0
)
""")
db.commit()

def flashgram_request(endpoint, data=None):
    url = f"http://{FLASHGRAM_IP}/{endpoint}"
    return requests.post(url, json=data or {}, timeout=15)

def add_balance(user_id, amount):
    db.execute("""
    INSERT INTO balances(user_id, balance)
    VALUES (?, ?)
    ON CONFLICT(user_id)
    DO UPDATE SET balance = balance + excluded.balance
    """, (str(user_id), amount))
    db.commit()

print("Flashgram bot altyapısı hazır.")
