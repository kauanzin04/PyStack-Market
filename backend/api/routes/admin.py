from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func

from backend.database.session import get_db

from backend.database.models.user import User
from backend.database.models.product import Product
from backend.database.models.order import Order

from backend.core.admin import get_current_admin

from backend.schemas.orders import OrderResponse
from backend.schemas.user import UserResponse

from fastapi import HTTPException

from backend.services.admin_service import (
    deactivate_product,
    activate_product,
    update_stock,
    update_price
)

from backend.schemas.admin import (
    UpdateStock,
    UpdatePrice
)

from backend.schemas.products import ProductResponse

router = APIRouter(
    prefix="/admin",
    tags=["Admin"]
)

@router.get("/dashboard")
def dashboard(
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin)
):

    users = db.query(User).count()

    products = db.query(Product).count()

    orders = db.query(Order).count()

    pending_orders = (
        db.query(Order)
        .filter(
            Order.status == "PENDING"
        )
        .count()
    )

    paid_orders = (
        db.query(Order)
        .filter(
            Order.status == "PAID"
        )
        .count()
    )

    revenue = (
        db.query(
            func.coalesce(
                func.sum(Product.price),
                0
            )
        ).scalar()
    )

    return {

        "users": users,

        "products": products,

        "orders": orders,

        "pending_orders": pending_orders,

        "paid_orders": paid_orders,

        "estimated_revenue": revenue

    }

@router.get(
    "/orders",
    response_model=list[OrderResponse]
)
def list_all_orders(
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin)
):

    return (
        db.query(Order)
        .order_by(Order.created_at.desc())
        .all()
    )

@router.put(
    "/orders/{order_id}/ship",
    response_model=OrderResponse
)
def ship_order(
    order_id: str,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin)
):

    order = db.query(Order).filter(
        Order.id == order_id
    ).first()

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Pedido não encontrado."
        )

    if order.status != "PAID":
        raise HTTPException(
            status_code=400,
            detail="Somente pedidos pagos podem ser enviados."
        )

    order.status = "SHIPPED"

    db.commit()
    db.refresh(order)

    return order

@router.put(
    "/orders/{order_id}/deliver",
    response_model=OrderResponse
)
def deliver_order(
    order_id: str,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin)
):

    order = db.query(Order).filter(
        Order.id == order_id
    ).first()

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Pedido não encontrado."
        )

    if order.status != "SHIPPED":
        raise HTTPException(
            status_code=400,
            detail="Pedido ainda não foi enviado."
        )

    order.status = "DELIVERED"

    db.commit()
    db.refresh(order)

    return order

@router.get(
    "/users",
    response_model=list[UserResponse]
)
def list_users(
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin)
):

    return db.query(User).all()