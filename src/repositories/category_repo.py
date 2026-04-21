from sqlmodel.ext.asyncio.session import AsyncSession

from src.models.category import Category
from src.repositories.base import BaseRepository


class CategoryRepository(BaseRepository[Category]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(Category, session)

    async def get_all(self) -> list[Category]:
        return await self.get_all_cached(cache_key="categories", ttl=86400)
