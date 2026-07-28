from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from backend.database.session import get_db
from backend.database.models.user import User
from backend.schemas.user import UserCreate
from backend.core.security import hash_password


router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.get("/")
def list_users(
    db: Session = Depends(get_db)
):
    users = db.query(User).all()

    return users


@router.post("/")
def create_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):

    new_user = User(
        first_name=user.first_name,
        last_name=user.last_name,
        username=user.username,
        email=user.email,
        password_hash=hash_password(user.password)
    )

    try:
        db.add(new_user)
        db.commit()
        db.refresh(new_user)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=400,
            detail="Email ou username já cadastrado."
        )

    return new_user
