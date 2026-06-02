from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class ProductBase(BaseModel):
    title: str
    description: Optional[str] = None
    price: float = Field(gt=0, description="El precio debe ser estrictamente positivo")
    stock: Optional[int] = Field(default=0, ge=0, description="El stock no puede ser negativo")
    image: Optional[str] = None

class ProductCreate(ProductBase):
    pass

class ProductUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = Field(default=None, gt=0, description="El precio debe ser estrictamente positivo")
    stock: Optional[int] = Field(default=None, ge=0, description="El stock no puede ser negativo")
    image: Optional[str] = None

class ProductResponse(ProductBase):
    id: int = Field(alias="_id")
    created_at: datetime = Field(alias="createdAt")

    class Config:
        populate_by_name = True
        from_attributes = True
