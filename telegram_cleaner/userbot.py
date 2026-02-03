import asyncio, os, logging
from telethon import TelegramClient
from telethon.tl.functions.channels import GetParticipantsRequest
from telethon.tl.types import ChannelParticipantsSearch

from config import API_ID, API_HASH, BAN_DELAY_SECONDS, MAX_BANS_PER_CYCLE
from stats import save

os.makedirs("logs", exist_ok=True)
os.makedirs("sessions", exist_ok=True)

logging.basicConfig(filename="logs/cleaner.log", level=logging.INFO)

client = TelegramClient("sessions/user", API_ID, API_HASH)

async def clean_chat(chat_id):
    await client.start()
    deleted = []
    offset = 0

    while len(deleted) < MAX_BANS_PER_CYCLE:
        res = await client(GetParticipantsRequest(
            chat_id, ChannelParticipantsSearch(""), offset, 100, hash=0
        ))

        if not res.users:
            break

        for u in res.users:
            if u.deleted:
                deleted.append(u)

        offset += 100

    for u in deleted:
        try:
            await client.kick_participant(chat_id, u.id)
            await asyncio.sleep(BAN_DELAY_SECONDS)
        except:
            pass

    await save(len(deleted))
    logging.info(f"Deleted {len(deleted)} from {chat_id}")
