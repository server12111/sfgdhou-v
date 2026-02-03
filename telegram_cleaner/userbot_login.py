from telethon import TelegramClient
from config import API_ID, API_HASH
import os

os.makedirs("sessions", exist_ok=True)

with TelegramClient("sessions/user", API_ID, API_HASH) as client:
    print("User account logged in successfully")
