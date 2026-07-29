from uuid import UUID

from pydantic import BaseModel


class PixPayment(BaseModel):
    order_id: UUID


class CardPayment(BaseModel):
    order_id: UUID
    card_number: str
    holder_name: str
    cvv: str
    expiration: str


class BoletoPayment(BaseModel):
    order_id: UUID
