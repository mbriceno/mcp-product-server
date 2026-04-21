from typing import Any

from pydantic import BaseModel, Field


class ProductBase(BaseModel):
    category_id: int
    name: str = Field(..., min_length=1, max_length=200)
    sku: str = Field(..., min_length=1, max_length=50)
    price: float = Field(..., gt=0)
    stock: int = Field(..., ge=0)
    additional_metadata: dict[str, Any] = Field(default_factory=dict)


class ProductCreate(ProductBase):
    pass


class ProductUpdate(ProductBase):
    category_id: int | None = None
    name: str | None = Field(None, min_length=1, max_length=200)
    sku: str | None = Field(None, min_length=1, max_length=50)
    price: float | None = Field(None, gt=0)
    stock: int | None = Field(None, ge=0)


class Product(ProductBase):
    id: int

    class Config:
        from_attributes = True
