from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database.session import get_db

from backend.database.models.cart import Cart
from backend.database.models.cart_item import CartItem
from backend.database.models.product import Product
from backend.database.models.user import User

from backend.schemas.cart import (
    CartResponse,
    CartItemCreate
)

from backend.core.dependencies import get_current_user


router = APIRouter(
    prefix="/cart",
    tags=["Cart"]
)


@router.get("/", response_model=CartResponse)
def get_cart(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    cart = db.query(Cart).filter(
        Cart.user_id == current_user.id
    ).first()


    if cart is None:
        cart = Cart(
            user_id=current_user.id
        )

        db.add(cart)
        db.commit()
        db.refresh(cart)


    return cart



@router.post("/items")
def add_item(
    item: CartItemCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    cart = db.query(Cart).filter(
        Cart.user_id == current_user.id
    ).first()


    if cart is None:
        cart = Cart(
            user_id=current_user.id
        )

        db.add(cart)
        db.commit()
        db.refresh(cart)


    product = db.query(Product).filter(
        Product.id == item.product_id
    ).first()


    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Produto não encontrado."
        )


    cart_item = db.query(CartItem).filter(
        CartItem.cart_id == cart.id,
        CartItem.product_id == product.id
    ).first()


    if cart_item:
        cart_item.quantity += item.quantity

    else:
        cart_item = CartItem(
            cart_id=cart.id,
            product_id=product.id,
            quantity=item.quantity
        )

        db.add(cart_item)


    db.commit()
    db.refresh(cart_item)


    return {
        "message": "Produto adicionado ao carrinho."
    }