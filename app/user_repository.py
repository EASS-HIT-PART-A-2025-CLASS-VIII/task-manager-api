from typing import Optional
from sqlmodel import Session, select
from app.models import UserCreate
from app.database import UserDB
from app.auth import hash_password

class UserRepository:
    """Repository for managing users"""
    
    def get_by_username(self, username: str, session: Session) -> Optional[UserDB]:
        """Get user by username"""
        statement = select(UserDB).where(UserDB.username == username)
        result = session.exec(statement)
        return result.first()
    
    def get_by_email(self, email: str, session: Session) -> Optional[UserDB]:
        """Get user by email"""
        statement = select(UserDB).where(UserDB.email == email)
        return session.exec(statement).first()
    
    def create(self, user_data: UserCreate, session: Session) -> UserDB:
        """Create new user"""
        # Hash the password
        password_hash = hash_password(user_data.password)
        
        # Create user
        new_user = UserDB(
            username=user_data.username,
            email=user_data.email,
            password_hash=password_hash
        )
        
        session.add(new_user)
        session.commit()
        session.refresh(new_user)
        return new_user

user_repository = UserRepository()