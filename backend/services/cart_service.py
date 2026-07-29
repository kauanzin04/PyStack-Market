from sqlalchemy.orm import Session

from backend.database.models.cart import Cart
from backend.database.models.cart_item import CartItem
from backend.database.models.product import Product
from backend.database.models.user import User


def get_or_create_cart(
    db: Session,
    user: User
):
    cart = db.query(Cart).filter(
        Cart.user_id == user.id
    ).first()

    if cart:
        return cart

    cart = Cart(
        user_id=user.id
    )

    db.add(cart)
    db.commit()
    db.refresh(cart)

    return cart



def add_item_to_cart(
    db: Session,
    cart: Cart,
    product_id,
    quantity: int
):

    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if not product:
        return None


    item = db.query(CartItem).filter(
        CartItem.cart_id == cart.id,
        CartItem.product_id == product_id
    ).first()


    if item:
        item.quantity += quantity

    else:
        item = CartItem(
            cart_id=cart.id,
            product_id=product_id,
            quantity=quantity
        )

        db.add(item)


    db.commit()
    db.refresh(cart)

    return cart
