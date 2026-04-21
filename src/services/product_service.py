import json

from sqlalchemy.ext.asyncio import AsyncSession

from src.core.cache import cache
from src.models.product import Product
from src.repositories.product_repo import ProductRepository


class ProductService:
    def __init__(self, session: AsyncSession) -> None:
        self.repo = ProductRepository(session)

    async def search(
        self,
        name: str | None,
        category_id: int | None,
        after_id: int | None,
        limit: int,
    ) -> list[Product]:
        cache_key = self.repo.get_search_cache_key(
            name, category_id, after_id, limit,
        )
        cached = await cache.client.get(cache_key)
        if cached:
            return [
                Product.model_validate_json(item)
                for item in json.loads(cached)
            ]

        products = await self.repo.get_paged(
            after_id, limit, name, category_id,
        )
        await cache.client.set(
            cache_key,
            json.dumps([p.model_dump_json() for p in products]),
            ex=600,
        )
        return products

    async def get_by_id(self, id: int) -> Product | None:
        cache_key = f"product:{id}"
        cached = await cache.client.get(cache_key)
        if cached:
            return Product.model_validate_json(cached)

        product = await self.repo.get_by_id(id)
        if product:
            await cache.client.set(
                cache_key, product.model_dump_json(), ex=600,
            )
        return product
