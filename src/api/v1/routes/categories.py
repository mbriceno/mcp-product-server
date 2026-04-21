from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query

from src.api.v1.dependencies import get_category_service, get_product_service
from src.core.exceptions import handle_service_exception
from src.models.category import Category
from src.models.product import Product
from src.services.category_service import CategoryService
from src.services.product_service import ProductService

router = APIRouter(prefix="/v1")


@router.get("/categories", response_model=list[Category])
async def get_categories(
    service: Annotated[CategoryService, Depends(get_category_service)],
):
    try:
        return await service.get_all()
    except Exception as e:
        await handle_service_exception(e)


@router.get("/products")
async def search_products(
    name: Annotated[str | None, Query()] = None,
    category_id: Annotated[int | None, Query()] = None,
    after_id: Annotated[int | None, Query()] = None,
    limit: Annotated[int, Query(le=100)] = 10,
    service: Annotated[ProductService, Depends(get_product_service)] = None,
) -> list[Product]:
    try:
        return await service.search(name, category_id, after_id, limit)
    except Exception as e:
        await handle_service_exception(e)


@router.get("/products/{product_id}")
async def get_product(
    product_id: int,
    service: Annotated[ProductService, Depends(get_product_service)],
) -> Product:
    def ensure_product(p: Product | None) -> None:
        if not p:
            raise HTTPException(status_code=404, detail="Product not found")

    try:
        product = await service.get_by_id(product_id)
        ensure_product(product)
    except Exception as e:
        await handle_service_exception(e)
    else:
        return product
