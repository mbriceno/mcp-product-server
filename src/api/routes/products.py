from typing import List, Optional
from fastapi import APIRouter, Query
from src.api.schemas.product import Product
from src.services.product_service import product_service

from fastapi import APIRouter, Query, HTTPException

router = APIRouter(prefix="/products", tags=["Products"])

@router.get("", response_model=List[Product])
async def search_products(
    q: Optional[str] = Query(None, description="Search by name or SKU"),
    category_id: Optional[str] = Query(None, description="Filter by category ID"),
    min_price: Optional[float] = Query(None, description="Minimum price"),
    max_price: Optional[float] = Query(None, description="Maximum price")
):
    return await product_service.search(
        query=q,
        category_id=category_id,
        min_price=min_price,
        max_price=max_price
    )

@router.get("/{product_id}", response_model=Product)
async def get_product(product_id: str):
    product = await product_service.get_by_id(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.patch("/{product_id}/stock")
async def update_stock(product_id: str, stock: int = Query(..., ge=0)):
    await product_service.update_stock(product_id, stock)
    return {"message": "Stock updated and cache invalidated"}
