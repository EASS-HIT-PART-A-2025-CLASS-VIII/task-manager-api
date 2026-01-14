from sqlmodel import SQLModel, Field, create_engine, Session
from datetime import datetime, date, time
from typing import Optional

# Database configuration
DATABASE_URL = "sqlite:///./tasks.db"
engine = create_engine(DATABASE_URL, echo=True)

# Database model
class TaskDB(SQLModel, table=True):
    __tablename__ = "tasks"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str = Field(max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    completed: bool = Field(default=False)
    favorite: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.now)
    due_date: Optional[date] = Field(default=None)
    due_time: Optional[time] = Field(default=None)
    recurring: Optional[str] = Field(default=None, max_length=20)

class UserDB(SQLModel, table=True):
    """Database model for users"""
    __tablename__ = "users"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(unique=True, max_length=50)
    email: str = Field(max_length=100)
    password_hash: str = Field(max_length=255)
    created_at: datetime = Field(default_factory=datetime.now)
    
def create_db_and_tables():
    """Create database and tables"""
    SQLModel.metadata.create_all(engine)

def get_session():
    """Get database session"""
    with Session(engine) as session:
        yield session
        
def get_engine():
    """Get databace engine"""
    return engine