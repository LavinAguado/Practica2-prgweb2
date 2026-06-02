from fastapi import APIRouter
from api.routes import auth, users, products

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/api/auth", tags=["auth"])
api_router.include_router(users.router, prefix="/api/users", tags=["users"])
api_router.include_router(products.router, prefix="/api/products", tags=["products"])
