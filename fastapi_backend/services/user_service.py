from sqlalchemy.orm import Session
from schemas.user import UserCreate, UserUpdateRole
from repositories.user_repository import user_repository
from core.exceptions import ConflictException, NotFoundException, BadRequestException

def register_user(db: Session, user_in: UserCreate):
    existing_user_email = user_repository.get_by_email(db, email=user_in.email)
    existing_user_username = user_repository.get_by_username(db, username=user_in.username)
    
    if existing_user_email or existing_user_username:
        raise ConflictException("Usuario o email ya existe")
        
    return user_repository.create(db, obj_in=user_in)

def list_users(db: Session):
    return user_repository.get_all(db, skip=0, limit=100)

def update_user_role(db: Session, user_id: int, role_update: UserUpdateRole):
    if role_update.role not in ["user", "admin"]:
        raise BadRequestException("Rol no válido")
        
    user = user_repository.get(db, id=user_id)
    if not user:
        raise NotFoundException("Usuario no encontrado")
        
    return user_repository.update(db, db_obj=user, obj_in=role_update)

def delete_user(db: Session, user_id: int, current_user_id: int):
    if user_id == current_user_id:
        raise BadRequestException("No puedes eliminarte a ti mismo")
        
    user = user_repository.get(db, id=user_id)
    if not user:
        raise NotFoundException("Usuario no encontrado")
        
    user_repository.remove(db, id=user_id)
    return {"message": "Usuario eliminado"}
