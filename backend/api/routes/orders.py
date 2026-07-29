from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database.session import get_db

from backend.database.models.cart import Cart
from backend.database.models.user import User

from backend.schemas.orders import OrderResponse

from backend.services.order_service import create_order, get_orders, get_order

from backend.core.dependencies import get_current_user

from backend.services.order_service import (
    create_order,
    get_orders,
    get_order,
    cancel_order
)


router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)


@router.post(
    "/",
    response_model=OrderResponse
)
def checkout(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    cart = db.query(Cart).filter(
        Cart.user_id == current_user.id
    ).first()

    if cart is None:
        raise HTTPException(
            status_code=404,
            detail="Carrinho não encontrado."
        )

    if len(cart.items) == 0:
        raise HTTPException(
            status_code=400,
            detail="Carrinho vazio."
        )

    order = create_order(
        db,
        current_user,
        cart
    )

    return order

@router.get(
    "/",
    response_model=list[OrderResponse]
)
def list_orders(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    return get_orders(
        db,
        current_user
    )

@router.get(
    "/{order_id}",
    response_model=OrderResponse
)
def get_order_by_id(
    order_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    order = get_order(
        db,
        current_user,
        order_id
    )

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Pedido não encontrado."
        )

    return order

@router.put(
    "/{order_id}/cancel",
    response_model=OrderResponse
)
def cancel_order_route(
    order_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    return cancel_order(
        db,
        current_user,
        order_id
    )
