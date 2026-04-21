# Quickstart: Refactor Product API to SQLModel

## Local Development (Docker Compose)

1. **Configure Environment**:
   ```bash
   cp .env.example .env
   # Update DB_PASSWORD and REDIS_URL if needed
   ```

2. **Launch Stack**:
   ```bash
   docker-compose up --build
   ```

3. **Verify Health**:
   - API: `http://localhost:8000/health`
   - Documentation: `http://localhost:8000/docs`

## Validation Scenarios

### Scenario 1: Initial Data Load
- Trigger database migrations (handled by Docker entrypoint).
- Verify empty responses for `/categories` and `/products`.

### Scenario 2: Cache-Aside Verification
- Request `/products/1`.
- Verify Redis contains `product:1`.
- Request `/products/1` again and check headers or logs for "Cache Hit".

### Scenario 3: Search Hashing
- Search `/products?name=camera&limit=5`.
- Verify Redis contains a key starting with `search:`.
- Perform the same search and verify it hits the cache.
