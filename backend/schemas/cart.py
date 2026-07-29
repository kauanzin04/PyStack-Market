from uuid import UUID

from pydantic import BaseModel

from backend.schemas.products import ProductResponse


class CartItemCreate(BaseModel):
    product_id: UUID
    quantity: int = 1


class CartItemResponse(BaseModel):
    id: UUID
    quantity: int
    product: ProductResponse

    class Config:
        from_attributes = True


class CartResponse(BaseModel):
    id: UUID
    items: list[CartItemResponse]

    class Config:
        from_attributes = True