import json
import hashlib
from typing import List, Optional
from src.api.schemas.product import Product
from src.core.database import db
from src.core.cache import cache

class ProductService:
    POPULAR_QUERIES_KEY = "popular_searches"
    SEARCH_CACHE_PREFIX = "search:"
    SEARCH_CACHE_TTL = 300  # 5 minutes for cached searches
    TOP_N_POPULAR = 100

    @staticmethod
    def _generate_cache_key(query: str, category_id: Optional[str], min_price: Optional[float], max_price: Optional[float]) -> str:
        params = f"q={query}&cat={category_id}&min={min_price}&max={max_price}"
        return f"{ProductService.SEARCH_CACHE_PREFIX}{hashlib.md5(params.encode()).hexdigest()}"

    @staticmethod
    def _generate_product_cache_key(product_id: str) -> str:
        return f"product:{product_id}"

    @staticmethod
    async def search(
        query: Optional[str] = None,
        category_id: Optional[str] = None,
        min_price: Optional[float] = None,
        max_price: Optional[float] = None
    ) -> List[Product]:
        cache_key = ProductService._generate_cache_key(query or "", category_id, min_price, max_price)
        
        # Check if this query is "popular" and in cache
        is_popular = False
        if query:
            # Increment frequency in Redis Sorted Set
            await cache.client.zincrby(ProductService.POPULAR_QUERIES_KEY, 1, query)
            # Check rank
            rank = await cache.client.zrevrank(ProductService.POPULAR_QUERIES_KEY, query)
            if rank is not None and rank < ProductService.TOP_N_POPULAR:
                is_popular = True

        if is_popular:
            cached_results = await cache.get(cache_key)
            if cached_results:
                return [Product(**p) for p in json.loads(cached_results)]

        # DB Search
        sql = "SELECT id, category_id, name, sku, price, stock, metadata FROM products WHERE 1=1"
        params = []
        if query:
            sql += " AND (name ILIKE %s OR sku ILIKE %s)"
            params.extend([f"%{query}%", f"%{query}%"])
        if category_id:
            sql += " AND category_id = %s"
            params.append(category_id)
        if min_price is not None:
            sql += " AND price >= %s"
            params.append(min_price)
        if max_price is not None:
            sql += " AND price <= %s"
            params.append(max_price)

        async with db.pool.connection() as conn:
            async with conn.cursor() as cur:
                await cur.execute(sql, params)
                rows = await cur.fetchall()
                products = [
                    Product(id=row[0], category_id=row[1], name=row[2], sku=row[3], price=float(row[4]), stock=row[5], metadata=row[6])
                    for row in rows
                ]

        # Cache if popular
        if is_popular and products:
            await cache.set(
                cache_key,
                json.dumps([p.model_dump(mode="json") for p in products]),
                ttl=ProductService.SEARCH_CACHE_TTL
            )

        return products

    @staticmethod
    async def get_by_id(product_id: str) -> Optional[Product]:
        cache_key = ProductService._generate_product_cache_key(product_id)
        
        # Try cache
        cached_product = await cache.get(cache_key)
        if cached_product:
            return Product(**json.loads(cached_product))

        # DB Fetch
        async with db.pool.connection() as conn:
            async with conn.cursor() as cur:
                await cur.execute(
                    "SELECT id, category_id, name, sku, price, stock, metadata FROM products WHERE id = %s",
                    (product_id,)
                )
                row = await cur.fetchone()
                if not row:
                    return None
                
                product = Product(
                    id=row[0], category_id=row[1], name=row[2], 
                    sku=row[3], price=float(row[4]), stock=row[5], 
                    metadata=row[6]
                )

        # Cache product (no TTL, invalidated on stock change)
        await cache.set(cache_key, json.dumps(product.model_dump(mode="json")))
        return product

    @staticmethod
    async def update_stock(product_id: str, new_stock: int):
        async with db.pool.connection() as conn:
            async with conn.cursor() as cur:
                await cur.execute(
                    "UPDATE products SET stock = %s WHERE id = %s",
                    (new_stock, product_id)
                )
        
        # Invalidate cache
        await cache.delete(ProductService._generate_product_cache_key(product_id))

product_service = ProductService()
