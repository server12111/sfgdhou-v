import aiosqlite

DB = "data.db"

async def init_db():
    async with aiosqlite.connect(DB) as db:
        await db.execute("CREATE TABLE IF NOT EXISTS chats (chat_id INTEGER PRIMARY KEY)")
        await db.execute("CREATE TABLE IF NOT EXISTS stats (date TEXT, count INTEGER)")
        await db.execute("CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value INTEGER)")
        await db.execute("INSERT OR IGNORE INTO settings VALUES ('enabled', 0)")
        await db.commit()

async def add_chat(chat_id):
    async with aiosqlite.connect(DB) as db:
        await db.execute("INSERT OR IGNORE INTO chats VALUES (?)", (chat_id,))
        await db.commit()

async def get_chats():
    async with aiosqlite.connect(DB) as db:
        cur = await db.execute("SELECT chat_id FROM chats")
        return [x[0] for x in await cur.fetchall()]

async def enable():
    async with aiosqlite.connect(DB) as db:
        await db.execute("UPDATE settings SET value=1 WHERE key='enabled'")
        await db.commit()

async def disable():
    async with aiosqlite.connect(DB) as db:
        await db.execute("UPDATE settings SET value=0 WHERE key='enabled'")
        await db.commit()

async def is_enabled():
    async with aiosqlite.connect(DB) as db:
        cur = await db.execute("SELECT value FROM settings WHERE key='enabled'")
        return (await cur.fetchone())[0] == 1
