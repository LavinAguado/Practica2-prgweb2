from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from database.database import get_db
from schemas.product import ProductCreate, ProductUpdate, ProductResponse
from models.user import User
from services import product_service
from api.dependencies import get_current_user, get_current_admin

router = APIRouter()

@router.get("/", response_model=List[ProductResponse])
def list_products(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return product_service.get_all_products(db)

@router.post("/", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
def create_product(
    product_in: ProductCreate,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):
    return product_service.create_product(db, product_in)

@router.get("/{product_id}", response_model=ProductResponse)
def get_product(
    product_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return product_service.get_product(db, product_id)

@router.put("/{product_id}", response_model=ProductResponse)
def update_product(
    product_id: int,
    product_in: ProductUpdate,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):
    return product_service.update_product(db, product_id, product_in)

@router.delete("/{product_id}")
def delete_product(
    product_id: int,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):
    return product_service.delete_product(db, product_id)
