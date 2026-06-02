from typing import Optional
from sqlalchemy.orm import Session
from repositories.base import BaseRepository
from models.user import User
from schemas.user import UserCreate, UserUpdateRole
from core.security import get_password_hash

class UserRepository(BaseRepository[User, UserCreate, UserUpdateRole]):
    def get_by_email(self, db: Session, email: str) -> Optional[User]:
        return db.query(self.model).filter(self.model.email == email).first()

    def get_by_username(self, db: Session, username: str) -> Optional[User]:
        return db.query(self.model).filter(self.model.username == username).first()

    def create(self, db: Session, *, obj_in: UserCreate) -> User:
        db_obj = User(
            username=obj_in.username,
            email=obj_in.email,
            password=get_password_hash(obj_in.password),
            role=obj_in.role or "user"
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

user_repository = UserRepository(User)
