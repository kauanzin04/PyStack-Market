from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database.session import get_db

from backend.schemas.auth import LoginSchema, TokenSchema
from backend.services.auth_service import get_user_by_email

from backend.core.security import verify_password
from backend.core.jwt import create_access_token

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post(
    "/login",
    response_model=TokenSchema
)
def login(
    data: LoginSchema,
    db: Session = Depends(get_db)
):

    user = get_user_by_email(
        db,
        data.email
    )

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="Email ou senha inválidos."
        )

    if not verify_password(
        data.password,
        user.password_hash
    ):
        raise HTTPException(
            status_code=401,
            detail="Email ou senha inválidos."
        )

    access_token = create_access_token(
        {
            "sub": str(user.id),
            "email": user.email,
            "role": user.role.name if user.role else None
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }