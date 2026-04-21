import json
from typing import Generic, TypeVar

from sqlmodel import SQLModel, select
from sqlmodel.ext.asyncio.session import AsyncSession

from src.core.cache import cache

T = TypeVar("T", bound=SQLModel)


class BaseRepository(Generic[T]):
    def __init__(self, model: type[T], session: AsyncSession) -> None:
        self.model = model
        self.session = session

    async def get_all_cached(self, cache_key: str, ttl: int = 3600) -> list[T]:
        if cache.client:
            cached = await cache.client.get(cache_key)
            if cached:
                return [
                    self.model.model_validate_json(item)
                    for item in json.loads(cached)
                ]

        results = (await self.session.exec(select(self.model))).all()

        if cache.client:
            await cache.client.set(
                cache_key,
                json.dumps([r.model_dump_json() for r in results]),
                ex=ttl,
            )
        return results

    async def get_by_id(self, id: int) -> T | None:
        return await self.session.get(self.model, id)
