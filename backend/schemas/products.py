from datetime import datetime
from uuid import UUID

from pydantic import BaseModel

from backend.schemas.category import CategoryResponse


class ProductCreate(BaseModel):
    name: str
    description: str = ""
    price: float
    stock: int = 0
    image: str = ""
    category_id: int | None = None


class ProductResponse(BaseModel):
    id: UUID
    name: str
    description: str
    price: float
    stock: int
    image: str
    is_active: bool
    created_at: datetime
    category: CategoryResponse | None = None

    class Config:
        from_attributes = True
        