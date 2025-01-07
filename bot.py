# Dependencies:
# pip install requests
# pip install python-telegram-bot
from typing import Final
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import requests
from newscraper import message

automatedtext = "Hello"

TOKEN: Final = "YOUR_TELEGRAM_BOT_TOKEN"
BOT_USERNAME: Final = "@SGHealthNewsBot"
BASE_URL: Final = "https://api.telegram.org/botYOUR_TELEGRAM_BOT_TOKEN/"
BOT_CHECK: Final = "https://api.telegram.org/botYOUR_TELEGRAM_BOT_TOKEN/getUpdates"
CHANNEL_ID: Final = "YOUR_TELEGRAM_CHANNEL_ID"

print(message)
send_message = 'https://api.telegram.org/botYOUR_TELEGRAM_BOT_TOKEN/sendMessage?chat_id=YOUR_TELEGRAM_CHANNEL_ID&text={}'.format(message)
print(send_message)
requests.get(send_message)
