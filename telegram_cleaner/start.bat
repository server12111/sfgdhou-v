@echo off
title Telegram Cleaner

if not exist venv (
    python -m venv venv
)

call venv\Scripts\activate
pip install -r requirements.txt

start "BOT" cmd /k python bot.py
start "SCHEDULER" cmd /k python scheduler.py

echo Bot and scheduler started.
pause
