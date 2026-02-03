import aiosqlite
from datetime import datetime

DB = "data.db"

async def save(count):
    async with aiosqlite.connect(DB) as db:
        await db.execute(
            "INSERT INTO stats VALUES (?,?)",
            (datetime.now().strftime("%Y-%m-%d"), count)
        )
        await db.commit()

async def total():
    async with aiosqlite.connect(DB) as db:
        cur = await db.execute("SELECT SUM(count) FROM stats")
        return (await cur.fetchone())[0] or 0
