import asyncpg
from . import config

class PlainDBAdapter:
    def __init__(self):
        self.pool = None

    async def connect(self):
        self.pool = await asyncpg.create_pool(dsn=config.DB_URL)

    async def close(self):
        await self.pool.close()

    async def fetch(self, query: str, *args):
        async with self.pool.acquire() as conn:
            return await conn.fetch(query, *args)

db = PlainDBAdapter()