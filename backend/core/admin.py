from fastapi import Depends, HTTPException

from backend.database.models.user import User

from backend.core.dependencies import get_current_user


def get_current_admin(
    current_user: User = Depends(get_current_user)
):

    if (
        current_user.role is None
        or current_user.role.name != "ADMIN"
    ):

        raise HTTPException(
            status_code=403,
            detail="Apenas administradores podem acessar este recurso."
        )

    return current_user
