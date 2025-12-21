from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class TaskBase(BaseModel):
    """שדות משותפים למשימות"""
    title: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=1000)
    completed: bool = False
    favorite: bool = False
    
    
class TaskCreate(TaskBase):
    """יצירת משימה חדשה- משתמש שולח"""
    pass #יורש הכל מTaskBace

class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=1000)
    completed: Optional[bool] = None
    favorite: Optional[bool] = None  
    
    
class Task(TaskBase):
    """השרת מחזיר למשתמש"""
    id: int
    created_at: datetime
    
class config:
    from_attributes = True
    
# User models
class UserBase(BaseModel):
    """Base user model"""
    username: str = Field(min_length=3, max_length=50)
    email: str = Field(max_length=100)

class UserCreate(UserBase):
    """User creation model"""
    password: str = Field(min_length=4, max_length=72)

class UserLogin(BaseModel):
    """User login model"""
    username: str
    password: str

class User(UserBase):
    """User response model"""
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class Token(BaseModel):
    """Token response model"""
    access_token: str
    token_type: str