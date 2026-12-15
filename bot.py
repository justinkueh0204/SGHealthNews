# Dependencies:
# pip install -r requirements.txt
import os
from typing import Final
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import requests
from newscraper import message

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

automatedtext = "Hello"

TOKEN: Final = os.getenv("TELEGRAM_BOT_TOKEN", "")
BOT_USERNAME: Final = "@SGHealthNewsBot"
CHANNEL_ID: Final = os.getenv("TELEGRAM_CHANNEL_ID", "")

if not TOKEN or not CHANNEL_ID:
    raise ValueError(
        "Missing TELEGRAM_BOT_TOKEN or TELEGRAM_CHANNEL_ID environment variable. "
        "Copy .env.example to .env and fill in your credentials."
    )

BASE_URL: Final = f"https://api.telegram.org/bot{TOKEN}/"
BOT_CHECK: Final = f"{BASE_URL}getUpdates"

print(message)
response = requests.post(
    f"{BASE_URL}sendMessage",
    data={"chat_id": CHANNEL_ID, "text": message},
    timeout=30,
)
response.raise_for_status()
