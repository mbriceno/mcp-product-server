import hashlib

from sqlmodel import col, select
from sqlmodel.ext.asyncio.session import AsyncSession

from src.models.product import Product
from src.repositories.base import BaseRepository


class ProductRepository(BaseRepository[Product]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(Product, session)

    async def get_paged(
        self,
        after_id: int | None = None,
        limit: int = 10,
        name: str | None = None,
        category_id: int | None = None,
    ) -> list[Product]:
        query = select(Product)
        if after_id:
            query = query.where(Product.id > after_id)
        if name:
            query = query.where(col(Product.name).ilike(f"%{name}%"))
        if category_id:
            query = query.where(Product.category_id == category_id)

        query = query.order_by(Product.id).limit(limit)
        return (await self.session.exec(query)).all()

    @staticmethod
    def get_search_cache_key(
        name: str | None,
        category_id: int | None,
        after_id: int | None,
        limit: int,
    ) -> str:
        params = f"name={name}&cat={category_id}&after={after_id}&limit={limit}"
        return f"search:{hashlib.md5(params.encode()).hexdigest()}"
