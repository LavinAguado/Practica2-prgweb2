from sqlalchemy.orm import Session
from schemas.user import UserLogin
from core.security import verify_password, create_access_token
from core.exceptions import UnauthorizedException
from repositories.user_repository import user_repository

def authenticate_user(db: Session, credentials: UserLogin):
    user = user_repository.get_by_email(db, email=credentials.email)
    if not user:
        raise UnauthorizedException("Credenciales inválidas")
    
    if not verify_password(credentials.password, user.password):
        raise UnauthorizedException("Credenciales inválidas")

    token = create_access_token({"id": str(user.id)})
    
    return {
        "token": token,
        "user": {
            "id": user.id,
            "username": user.username,
            "role": user.role
        }
    }
