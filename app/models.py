from datetime import datetime, date, time
from typing import Optional
from pydantic import BaseModel, Field, field_validator
import re

# Task models
class TaskBase(BaseModel):
    """Base task model with common fields"""
    title: str = Field(min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=1000)
    completed: bool = False
    favorite: bool = False
    due_date: Optional[date] = None
    due_time: Optional[time] = None 
    recurring: Optional[str] = Field(None, pattern="^(daily|weekly|monthly)?$")

class TaskCreate(TaskBase):
    """Task creation model"""
    pass

class TaskUpdate(BaseModel):
    """Task update model - all fields optional"""
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=1000)
    completed: Optional[bool] = None
    favorite: Optional[bool] = None
    due_date: Optional[date] = None
    due_time: Optional[time] = None
    recurring: Optional[str] = None

    model_config = {
        "extra": "forbid"
    }

class Task(TaskBase):
    """Complete task model with ID and timestamp"""
    id: int
    created_at: datetime
    due_date: Optional[date] = None
    due_time: Optional[time] = None 
    recurring: Optional[str] = None 

    class Config:
        from_attributes = True

# User models
class UserBase(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    email: str = Field(max_length=100)

class UserCreate(UserBase):
    """User creation model"""
    password: str = Field(min_length=4, max_length=72)
    
    @field_validator('username')
    @classmethod
    def validate_username(cls, v):
        """
        Validate username contains only safe characters
        Prevents SQL injection attempts and special characters
        """
        # Only allow: letters, numbers, underscore, hyphen
        if not re.match(r'^[a-zA-Z0-9_-]+$', v):
            raise ValueError(
                'Username can only contain letters (a-z, A-Z), '
                'numbers (0-9), underscore (_) and hyphen (-)'
            )
        return v

class UserLogin(BaseModel):
    """User login model"""
    username: str
    password: str

class User(UserBase):
    """Complete user model"""
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class Token(BaseModel):
    """JWT token response"""
    access_token: str
    token_type: str