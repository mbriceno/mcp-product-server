
import redis.asyncio as redis

from src.core.config import settings


class Cache:
    def __init__(self) -> None:
        self.client: redis.Redis | None = None

    async def connect(self) -> None:
        if not self.client:
            self.client = redis.from_url(
                settings.REDIS_URL,
                encoding="utf-8",
                decode_responses=True,
            )

    async def disconnect(self) -> None:
        if self.client:
            await self.client.close()
            self.client = None


cache = Cache()
