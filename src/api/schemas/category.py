from uuid import UUID
from pydantic import BaseModel, Field

class CategoryBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    description: str | None = Field(None, max_length=500)

class CategoryCreate(CategoryBase):
    pass

class CategoryUpdate(CategoryBase):
    name: str | None = Field(None, min_length=1, max_length=100)

class Category(CategoryBase):
    id: UUID

    class Config:
        from_attributes = True
