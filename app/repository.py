from typing import Optional
from sqlmodel import Session, select
from app.models import TaskCreate, TaskUpdate
from app.database import TaskDB, engine

class TaskRepository:
    """Repository for managing tasks in SQLite database"""
    
    def get_all(self, session: Session) -> list[TaskDB]:
        """Get all tasks from database"""
        statement = select(TaskDB)
        results = session.exec(statement)
        return results.all()
    
    def get_by_id(self, task_id: int, session: Session) -> Optional[TaskDB]:
        """Get task by ID from database"""
        return session.get(TaskDB, task_id)
    
    def create(self, task_data: TaskCreate, session: Session) -> TaskDB:
        """Create a new task"""
        new_task = TaskDB(
            title=task_data.title,
            description=task_data.description,
            completed=task_data.completed,
            favorite=task_data.favorite,
            due_date=task_data.due_date,    
            due_time=task_data.due_time,   
            recurring=task_data.recurring      
        )
        session.add(new_task)
        session.commit()
        session.refresh(new_task)
        return new_task
    
    def update(self, task_id: int, task_data: TaskUpdate, session: Session) -> Optional[TaskDB]:
        """Update existing task in database"""
        existing_task = session.get(TaskDB, task_id)
        if not existing_task:
            return None
        
        update_data = task_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(existing_task, key, value)
        
        session.add(existing_task)
        session.commit()
        session.refresh(existing_task)
        return existing_task
    
    def delete(self, task_id: int, session: Session) -> bool:
        """Delete task from database"""
        task = session.get(TaskDB, task_id)
        if not task:
            return False
        
        session.delete(task)
        session.commit()
        return True

task_repository = TaskRepository()