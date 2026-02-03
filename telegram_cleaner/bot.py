import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import CommandStart

from config import BOT_TOKEN
from db import init_db, add_chat, enable, disable
from stats import total

bot = Bot(BOT_TOKEN)
dp = Dispatcher()

def menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="▶️ Start", callback_data="start")],
        [InlineKeyboardButton(text="⏹ Stop", callback_data="stop")],
        [InlineKeyboardButton(text="➕ Add chat", callback_data="add")],
        [InlineKeyboardButton(text="📊 Stats", callback_data="stats")]
    ])

@dp.message(CommandStart())
async def start(m):
    await m.answer("Telegram Cleaner", reply_markup=menu())

@dp.callback_query(F.data=="start")
async def s(c):
    await enable()
    await c.message.edit_text("Started", reply_markup=menu())

@dp.callback_query(F.data=="stop")
async def st(c):
    await disable()
    await c.message.edit_text("Stopped", reply_markup=menu())

@dp.callback_query(F.data=="add")
async def a(c):
    await c.message.edit_text("Forward message from chat", reply_markup=menu())

@dp.message(F.forward_from_chat)
async def f(m):
    await add_chat(m.forward_from_chat.id)
    await m.answer("Chat added", reply_markup=menu())

@dp.callback_query(F.data=="stats")
async def stats(c):
    await c.message.edit_text(
        f"Total deleted: {await total()}",
        reply_markup=menu()
    )

async def main():
    await init_db()
    await dp.start_polling(bot)

asyncio.run(main())
