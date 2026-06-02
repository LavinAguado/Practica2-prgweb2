from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from database.database import get_db
from schemas.user import UserResponse, UserUpdateRole
from models.user import User
from services import user_service
from api.dependencies import get_current_admin, get_current_user

router = APIRouter()

@router.get("/", response_model=List[UserResponse])
def get_users(
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):
    return user_service.list_users(db)

@router.put("/{user_id}/role", response_model=UserResponse)
def update_role(
    user_id: int,
    role_update: UserUpdateRole,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):
    return user_service.update_user_role(db, user_id=user_id, role_update=role_update)

@router.delete("/{user_id}")
def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):
    return user_service.delete_user(db, user_id=user_id, current_user_id=current_admin.id)
