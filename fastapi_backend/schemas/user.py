from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional

class UserBase(BaseModel):
    username: str
    email: EmailStr

class UserCreate(UserBase):
    password: str = Field(min_length=6, description="La contraseña debe tener al menos 6 caracteres")
    role: Optional[str] = "user"

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserUpdateRole(BaseModel):
    role: str

class UserResponse(UserBase):
    id: int = Field(alias="_id")
    role: str
    created_at: datetime = Field(alias="createdAt")

    class Config:
        populate_by_name = True
        from_attributes = True

class UserAuthResponse(BaseModel):
    id: int
    username: str
    role: str

    class Config:
        from_attributes = True
