# API Contracts: Refactor Product API to SQLModel

## Endpoints

### 1. GET /categories
- **Description**: List all categories.
- **Caching**: 24h (Cache-Aside).
- **Response**: `List[Category]`

### 2. GET /products
- **Description**: Search and filter products with keyset pagination.
- **Parameters**:
  - `name` (optional): Filter by name (ILIKE).
  - `category_id` (optional): Filter by category.
  - `after_id` (optional): For keyset pagination.
  - `limit` (optional, default 10): Page size.
- **Caching**: 5-10m (Hash-based cache on all params).
- **Response**: `List[Product]`

### 3. GET /products/{id}
- **Description**: Get product details by ID.
- **Caching**: 5-10m (Cache-Aside).
- **Response**: `Product`

## Error Responses
- **400 Bad Request**: Invalid query parameters.
- **404 Not Found**: Entity does not exist.
- **500 Internal Server Error**: Unexpected system failure.
