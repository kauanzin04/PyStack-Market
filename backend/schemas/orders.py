from datetime import datetime
from uuid import UUID

from pydantic import BaseModel

from backend.schemas.products import ProductResponse


class OrderItemResponse(BaseModel):
    id: UUID
    quantity: int
    price: float
    product: ProductResponse

    class Config:
        from_attributes = True


class OrderResponse(BaseModel):
    id: UUID
    status: str
    created_at: datetime
    items: list[OrderItemResponse]

    class Config:
        from_attributes = True
