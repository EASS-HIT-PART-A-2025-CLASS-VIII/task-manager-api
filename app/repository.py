from datetime import datetime
from typing import List, Optional
from app.models import Task, TaskCreate, TaskUpdate

class TaskRepository:
    """מחלקה שמנהלת את איחסון המשימות בזיכרון"""
    def __init__(self):
        self.tasks: dict[int, Task] = {}
        self.next_id: int = 1
        
    def get_all(self) -> list[Task]:
        """מחזיר את כל המשימות כרשימה"""
        return list(self.tasks.values())
    
    def get_by_id(self, task_id: int) -> Optional[Task]:
        """מחזיר משימה לפי ID, או None אם לא קיימת"""
        return self.tasks.get(task_id)

    def create(self, task_data: TaskCreate) -> Task:
        """יוצר משימה חדשה"""
        new_task = Task(id = self.next_id, title = task_data.title, 
        description = task_data.description, completed = task_data.completed, 
        created_at = datetime.now())
        self.tasks[self.next_id] = new_task
        self.next_id += 1
        return new_task

    def update(self, task_id: int, task_data: TaskUpdate) -> Optional[Task]:
        """מעדכן משימה קיימת- רק השדות שנשלחו על ידי המשתמש"""
        existing_task = self.tasks.get(task_id) #בודק אם המשימה קיימת
        if not existing_task:
            return None
        update_data = task_data.model_dump(exclude_unset=True) #מעדכן רק את השדות שנשלחו
        update_task = existing_task.model_copy(update=update_data) #יוצר משימה מעודכנת
        self.tasks[task_id] = update_task #שומר במילון
        return update_task
    
    def delete(self, task_id: int) -> bool:
        """מוחק את המשימה לפי הID שנשלח- במידה והצליח מחזיר True"""
        if task_id in self.tasks: #אם המשימה נמצאת במילון (לא נמחקה)
            del self.tasks[task_id]
            return True
        return False
 
task_repository = TaskRepository()