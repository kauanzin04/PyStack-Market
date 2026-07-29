from pydantic import BaseModel, EmailStr
from uuid import UUID
from datetime import datetime


class UserCreate(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: UUID
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    bio: str
    profile_picture: str
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True
