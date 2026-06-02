from sqlalchemy.orm import Session
from schemas.product import ProductCreate, ProductUpdate
from repositories.product_repository import product_repository
from core.exceptions import NotFoundException

def get_all_products(db: Session):
    return product_repository.get_all(db, skip=0, limit=100)

def get_product(db: Session, product_id: int):
    product = product_repository.get(db, id=product_id)
    if not product:
        raise NotFoundException("Producto no encontrado")
    return product

def create_product(db: Session, product_in: ProductCreate):
    return product_repository.create(db, obj_in=product_in)

def update_product(db: Session, product_id: int, product_in: ProductUpdate):
    product = product_repository.get(db, id=product_id)
    if not product:
        raise NotFoundException("Producto no encontrado")
        
    return product_repository.update(db, db_obj=product, obj_in=product_in)

def delete_product(db: Session, product_id: int):
    product = product_repository.get(db, id=product_id)
    if not product:
        raise NotFoundException("Producto no encontrado")
        
    product_repository.remove(db, id=product_id)
    return {"message": "Producto eliminado"}
