from fastapi import FastAPI, HTTPException, status
from typing import List
from app.models import Task, TaskCreate, TaskUpdate
from app.repository import task_repository

# יצירת אפליקציית FastAPI
app = FastAPI(
    title="Task Manager API",
    description="Simple task management system",
    version="1.0.0"
)

@app.get("/")
def read_root():
    """נקודת קצה בסיסית - בדיקה שהשרת רץ"""
    return {"message": "Welcome to Task Manager API", "docs": "/docs"}

@app.get("/tasks", response_model=List[Task])
def get_all_tasks():
    """מחזיר את כל המשימות"""
    return task_repository.get_all()

@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int):
    """מחזיר משימה ספציפית לפי ID"""
    task = task_repository.get_by_id(task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found"
        )
    return task

@app.post("/tasks", response_model=Task, status_code=status.HTTP_201_CREATED)
def create_task(task: TaskCreate):
    """יוצר משימה חדשה"""
    new_task = task_repository.create(task)
    return new_task

@app.put("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, task_update: TaskUpdate):
    """מעדכן משימה קיימת"""
    updated_task = task_repository.update(task_id, task_update)
    if not updated_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found"
        )
    return updated_task

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    """מוחק משימה"""
    success = task_repository.delete(task_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found"
        )
    return {"message": f"Task {task_id} deleted successfully"}