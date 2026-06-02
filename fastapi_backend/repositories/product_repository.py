from repositories.base import BaseRepository
from models.product import Product
from schemas.product import ProductCreate, ProductUpdate

class ProductRepository(BaseRepository[Product, ProductCreate, ProductUpdate]):
    pass

product_repository = ProductRepository(Product)
