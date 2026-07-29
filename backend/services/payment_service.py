from fastapi import HTTPException
from sqlalchemy.orm import Session

from backend.database.models.order import Order
from backend.database.models.user import User


def pay_order(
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

    if order.status != "PENDING":
        raise HTTPException(
            status_code=400,
            detail="Este pedido já foi pago."
        )

    order.status = "PAID"

    db.commit()
    db.refresh(order)

    return order
