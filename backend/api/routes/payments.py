from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database.session import get_db

from backend.database.models.user import User

from backend.schemas.orders import OrderResponse
from backend.schemas.payments import (
    PixPayment,
    CardPayment,
    BoletoPayment
)

from backend.core.dependencies import get_current_user

from backend.services.payment_service import pay_order


router = APIRouter(
    prefix="/payments",
    tags=["Payments"]
)


@router.post("/pix", response_model=OrderResponse)
def pay_pix(
    payment: PixPayment,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    return pay_order(
        db,
        current_user,
        payment.order_id
    )


@router.post("/card", response_model=OrderResponse)
def pay_card(
    payment: CardPayment,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    return pay_order(
        db,
        current_user,
        payment.order_id
    )


@router.post("/boleto", response_model=OrderResponse)
def pay_boleto(
    payment: BoletoPayment,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    return pay_order(
        db,
        current_user,
        payment.order_id
    )
