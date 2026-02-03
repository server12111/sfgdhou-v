import asyncio
from db import get_chats, is_enabled
from userbot import clean_chat
from config import CLEAN_INTERVAL_SECONDS

async def run():
    while True:
        if await is_enabled():
            for chat in await get_chats():
                await clean_chat(chat)
        await asyncio.sleep(CLEAN_INTERVAL_SECONDS)

asyncio.run(run())
