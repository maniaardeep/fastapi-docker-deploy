from pydantic import BaseModel, EmailStr, Field, ConfigDict
from datetime import datetime


class UserCreate(BaseModel):

    name: str = Field(min_length=2, max_length=100)

    email: EmailStr

    password: str = Field(min_length=8, max_length=128)


class UserUpdate(BaseModel):

    name: str | None = Field(default=None, min_length=2, max_length=100)

    email: EmailStr | None = None

    is_active: bool | None = None


class UserResponse(BaseModel):

    id: int

    name: str

    email: EmailStr

    is_active: bool

    created_at: datetime

    model_config = ConfigDict(from_attributes=True)