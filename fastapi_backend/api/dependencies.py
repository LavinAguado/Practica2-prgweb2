from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from database.database import get_db
from core.security import verify_token
from repositories.user_repository import user_repository
from models.user import User
from core.exceptions import UnauthorizedException, ForbiddenException

security = HTTPBearer()

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
) -> User:
    token = credentials.credentials
    payload = verify_token(token)
    
    if not payload:
        raise UnauthorizedException("Token inválido o expirado")
        
    user_id: str = payload.get("id")
    if user_id is None:
        raise UnauthorizedException("Token inválido")
        
    user = user_repository.get(db, id=int(user_id))
    if user is None:
        raise UnauthorizedException("Usuario no encontrado")
        
    return user

def get_current_admin(current_user: User = Depends(get_current_user)) -> User:
    if current_user.role != "admin":
        raise ForbiddenException("No tienes permisos suficientes")
    return current_user
