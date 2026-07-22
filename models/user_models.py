from datetime import datetime
from typing import Literal
from uuid import UUID
from pydantic import BaseModel, EmailStr, Field

# Register


class UserRegister(BaseModel):
    full_name: str = Field(min_length=3, max_length=100)
    email: EmailStr
    password: str = Field(min_length=6, max_length=128)

# Login


class UserLogin(BaseModel):
    email: EmailStr
    password: str = Field(min_length=6, max_length=128)

# Response Model


class UserResponse(BaseModel):
    id: UUID
    full_name: str
    email: EmailStr
    role: Literal["user", "admin"]
    is_active: bool  # bool -> boolean
    created_at: datetime

# Action Response Model


class UserActionResponse(BaseModel):
    message: str
    user: UserResponse

# Response Model for Token Access :


class TokenResponse(BaseModel):
    access_token: str
    token_type : str