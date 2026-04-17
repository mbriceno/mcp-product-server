from typing import List
from fastapi import APIRouter
from src.api.schemas.category import Category
from src.services.category_service import category_service

router = APIRouter(prefix="/categories", tags=["Categories"])

@router.get("", response_model=List[Category])
async def get_categories():
    return await category_service.get_all()
