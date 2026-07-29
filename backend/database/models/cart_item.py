import uuid

from sqlalchemy import ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID

from backend.database.base import Base


class CartItem(Base):
    __tablename__ = "cart_items"


    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )


    cart_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("carts.id"),
        nullable=False
    )


    product_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("products.id"),
        nullable=False
    )


    quantity: Mapped[int] = mapped_column(
        Integer,
        default=1
    )


    cart = relationship(
        "Cart",
        back_populates="items"
    )


    product = relationship(
        "Product"
    )
    