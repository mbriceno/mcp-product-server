import json
from typing import List
from src.api.schemas.category import Category
from src.core.database import db
from src.core.cache import cache
from src.core.config import settings

class CategoryService:
    CACHE_KEY = "categories_list"

    @staticmethod
    async def get_all() -> List[Category]:
        # Try cache first
        cached_data = await cache.get(CategoryService.CACHE_KEY)
        if cached_data:
            return [Category(**cat) for cat in json.loads(cached_data)]

        # Fetch from DB
        async with db.pool.connection() as conn:
            async with conn.cursor() as cur:
                await cur.execute("SELECT id, name, description FROM categories")
                rows = await cur.fetchall()
                categories = [
                    Category(id=row[0], name=row[1], description=row[2])
                    for row in rows
                ]

        # Save to cache
        if categories:
            await cache.set(
                CategoryService.CACHE_KEY,
                json.dumps([cat.model_dump(mode="json") for cat in categories]),
                ttl=settings.CATEGORY_CACHE_TTL
            )
            
        return categories

category_service = CategoryService()
