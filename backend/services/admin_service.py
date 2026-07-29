from fastapi import HTTPException
from sqlalchemy.orm import Session

from backend.database.models.product import Product


def get_product(db: Session, product_id):

    product = (
        db.query(Product)
        .filter(Product.id == product_id)
        .first()
    )

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Produto não encontrado."
        )

    return product


def deactivate_product(
    db: Session,
    product_id
):

    product = get_product(
        db,
        product_id
    )

    product.is_active = False

    db.commit()
    db.refresh(product)

    return product


def activate_product(
    db: Session,
    product_id
):

    product = get_product(
        db,
        product_id
    )

    product.is_active = True

    db.commit()
    db.refresh(product)

    return product


def update_stock(
    db: Session,
    product_id,
    stock
):

    product = get_product(
        db,
        product_id
    )

    product.stock = stock

    db.commit()
    db.refresh(product)

    return product


def update_price(
    db: Session,
    product_id,
    price
):

    product = get_product(
        db,
        product_id
    )

    product.price = price

    db.commit()
    db.refresh(product)

    return product

