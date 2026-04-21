from typing import Any, Optional

from sqlalchemy import JSON as SQLAlchemyJSON
from sqlmodel import Column, Field, Relationship, SQLModel


class Product(SQLModel, table=True):
    __tablename__ = "products"

    id: int | None = Field(default=None, primary_key=True)
    category_id: int = Field(foreign_key="categories.id", index=True)
    name: str = Field(index=True)
    sku: str = Field(unique=True)
    price: float
    stock: int
    additional_metadata: dict[str, Any] = Field(
        default_factory=dict, sa_column=Column(SQLAlchemyJSON),
    )

    category: Optional["Category"] = Relationship(back_populates="products")
