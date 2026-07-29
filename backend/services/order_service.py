from sqlalchemy.orm import Session

from backend.database.models.order import Order
from backend.database.models.order_item import OrderItem
from backend.database.models.cart import Cart
from backend.database.models.user import User


def create_order(
    db: Session,
    user: User,
    cart: Cart
):

    order = Order(
        user_id=user.id,
        status="PENDING"
    )

    db.add(order)
    db.flush()

    for item in cart.items:

        order_item = OrderItem(
            order_id=order.id,
            product_id=item.product.id,
            quantity=item.quantity,
            price=item.product.price
        )

        if item.product.stock < item.quantity:
            raise Exception(
                f"Estoque insuficiente para {item.product.name}"
    )

        item.product.stock -= item.quantity

        db.add(order_item)

    for item in cart.items:
        db.delete(item)

    db.commit()
    db.refresh(order)

    return order

from backend.database.models.order import Order


def get_orders(
    db: Session,
    user: User
):
    return (
        db.query(Order)
        .filter(Order.user_id == user.id)
        .order_by(Order.created_at.desc())
        .all()
    )


def get_order(
    db: Session,
    user: User,
    order_id
):
    return (
        db.query(Order)
        .filter(
            Order.id == order_id,
            Order.user_id == user.id
        )
        .first()
    )

from fastapi import HTTPException


def cancel_order(
    db: Session,
    user: User,
    order_id
):

    order = (
        db.query(Order)
        .filter(
            Order.id == order_id,
            Order.user_id == user.id
        )
        .first()
    )

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Pedido não encontrado."
        )

    if not order.can_cancel():
        raise HTTPException(
            status_code=400,
            detail="Este pedido não pode mais ser cancelado."
        )

    for item in order.items:
        item.product.stock += item.quantity

    order.status = "CANCELLED"

    db.commit()
    db.refresh(order)

    return order