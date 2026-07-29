from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from backend.database.session import get_db
from backend.database.models.user import User
from backend.database.models.role import Role

from backend.schemas.user import UserCreate, UserResponse

from backend.core.security import hash_password
from backend.core.dependencies import get_current_user


router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.get("/", response_model=list[UserResponse])
def list_users(
    db: Session = Depends(get_db)
):
    users = db.query(User).all()

    return users


@router.post("/", response_model=UserResponse)
def create_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):

    customer_role = db.query(Role).filter(
        Role.name == "CUSTOMER"
    ).first()

    if customer_role is None:
        raise HTTPException(
            status_code=500,
            detail="Role CUSTOMER não encontrada."
        )


    new_user = User(
        first_name=user.first_name,
        last_name=user.last_name,
        username=user.username,
        email=user.email,
        password_hash=hash_password(user.password),
        role_id=customer_role.id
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


@router.get("/me")
def get_me(
    current_user: User = Depends(get_current_user)
):
    return {
        "id": str(current_user.id),
        "first_name": current_user.first_name,
        "last_name": current_user.last_name,
        "username": current_user.username,
        "email": current_user.email,
        "role": current_user.role.name if current_user.role else None
    }
