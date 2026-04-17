from psycopg_pool import AsyncConnectionPool
from .config import settings

class Database:
    def __init__(self):
        self.pool = None

    async def connect(self):
        if not self.pool:
            self.pool = AsyncConnectionPool(
                conninfo=settings.DATABASE_URL,
                open=False,  # Don't open on init
                min_size=1,
                max_size=20,
            )
            await self.pool.open()

    async def disconnect(self):
        if self.pool:
            await self.pool.close()
            self.pool = None

db = Database()
