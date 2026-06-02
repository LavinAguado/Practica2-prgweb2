from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.database import get_db
from schemas.user import UserCreate, UserLogin
from schemas.token import Token
from services.user_service import register_user
from services.auth_service import authenticate_user
from core.security import create_access_token

router = APIRouter()

@router.post("/register", response_model=Token)
def register(user_in: UserCreate, db: Session = Depends(get_db)):
    # The express app returned token and user object directly
    user = register_user(db, user_in)
    token = create_access_token({"id": str(user.id)})
    
    return {
        "token": token,
        "user": {
            "id": user.id,
            "username": user.username,
            "role": user.role
        }
    }

@router.post("/login", response_model=Token)
def login(credentials: UserLogin, db: Session = Depends(get_db)):
    return authenticate_user(db, credentials)
