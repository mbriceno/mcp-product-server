from typing import TypeVar, Generic, List, Optional
from pydantic import BaseModel

T = TypeVar("T")

class ResponseBase(BaseModel, Generic[T]):
    success: bool = True
    message: Optional[str] = None
    data: Optional[T] = None

class PaginatedResponse(ResponseBase, Generic[T]):
    count: int
    items: List[T]
