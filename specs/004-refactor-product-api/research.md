# Research: Refactor Product API to SQLModel

## Decision 1: Keyset Pagination with SQLModel
- **Decision**: Use a combination of `LIMIT` and a `WHERE` clause on the primary key (or an indexed field) for pagination.
- **Rationale**: Keyset pagination is more performant than `OFFSET` for large datasets as it avoids scanning all previous rows.
- **Implementation**: The API will accept an `after_id` parameter. The query will be `select(Product).where(Product.id > after_id).limit(page_size)`.

## Decision 2: Search Query Hashing in Redis
- **Decision**: Hash the query parameters (stringified and sorted) using MD5 or SHA-256 to create a unique cache key.
- **Rationale**: Ensures that searches with the same parameters (even if in different order) hit the same cache entry.
- **Implementation**: `key = f"search:{hashlib.md5(str(params).encode()).hexdigest()}"`.

## Decision 3: Docker Multi-Stage Build
- **Decision**: Use a `python:3.11-slim` base image. Phase 1: Install build dependencies. Phase 2: Copy only the application and installed packages.
- **Rationale**: Reduces image size and security attack surface by excluding build tools from the final image.
- **Implementation**: Use `pip install --no-cache-dir` and separate `COPY` commands for `requirements.txt`.

## Decision 4: Cache-Aside Flow in Repository Layer
- **Decision**: Implement a generic `get_cached_or_db` method in a `BaseRepository`.
- **Rationale**: Centralizes cache logic and reduces code duplication across `CategoryRepository` and `ProductRepository`.
- **Implementation**:
  1. Generate cache key.
  2. `await redis.get(key)`.
  3. If found: `Model.model_validate_json(data)`.
  4. If not: `session.exec(select(Model)...)`, then `redis.setex(key, ttl, model.model_dump_json())`.
