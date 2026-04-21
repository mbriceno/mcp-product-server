# Data Model: Refactor Product API to SQLModel

## Entities

### Category
| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | int | Primary Key | Unique identifier |
| name | str | Unique, Indexed | Category name |
| description | Optional[str] | - | Category description |

### Product
| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | int | Primary Key | Unique identifier |
| category_id | int | Foreign Key (Category.id) | Link to category |
| name | str | Indexed | Product name |
| sku | str | Unique | Stock Keeping Unit |
| price | float | - | Product price |
| stock | int | - | Current inventory count |
| metadata | dict | JSONB | Extensible metadata |

## Relationships
- **Category (1) <-> (*) Product**: A category can contain multiple products.

## Validation Rules
- `name` cannot be empty.
- `sku` must be unique across all products.
- `price` must be non-negative.
- `stock` must be non-negative.
