from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class TaskBase(BaseModel):
    """שדות משותפים למשימות"""
    title: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=1000)
    completed: bool = False
    
    
class TaskCreate(TaskBase):
    """יצירת משימה חדשה- משתמש שולח"""
    pass #יורש הכל מTaskBace

class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=1000)
    completed: Optional[bool] = None  
    
    
class Task(TaskBase):
    """השרת מחזיר למשתמש"""
    id: int
    created_at: datetime
    
class config:
    from_attributes = True