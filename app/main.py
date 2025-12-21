from fastapi import FastAPI, HTTPException, Depends
from sqlmodel import Session
from app.models import Task, TaskCreate, TaskUpdate
from app.repository import task_repository
from app.database import create_db_and_tables, get_session, TaskDB
from datetime import timedelta
from fastapi.security import OAuth2PasswordRequestForm
from app.models import UserCreate, User, Token
from app.user_repository import user_repository
from app.auth import (
    verify_password,
    create_access_token,
    verify_token,
    oauth2_scheme,
    ACCESS_TOKEN_EXPIRE_MINUTES,
    get_current_user_from_token
)

# יצירת אפליקציית FastAPI
app = FastAPI(
    title="Task Manager API",
    description="Simple task management system",
    version="1.0.0"
)

# Create database and tables on startup
@app.on_event("startup")
def on_startup():
    create_db_and_tables()
    
@app.get("/")
def read_root():
    """נקודת קצה בסיסית - בדיקה שהשרת רץ"""
    return {"message": "Welcome to Task Manager API", "docs": "/docs"}

@app.get("/tasks", response_model=list[Task])
def get_all_tasks(
    session: Session = Depends(get_session), 
    current_user = Depends(get_current_user_from_token)
    ):
    """מחזיר את כל המשימות"""
    return task_repository.get_all(session)

@app.get("/me", response_model=User)
def get_current_user(
    token: str = Depends(oauth2_scheme),
    session: Session = Depends(get_session)
):
    """Get current logged-in user"""
    payload = verify_token(token)
    username = payload.get("sub")
    
    user = user_repository.get_by_username(username, session)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return user

@app.get("/tasks/{task_id}", response_model=Task)
def get_task(
    task_id: int, 
    session: Session = Depends(get_session),
    current_user = Depends(get_current_user_from_token)
    ):
    """מחזיר משימה ספציפית לפי ID"""
    task = task_repository.get_by_id(task_id, session)
    if not task:
        raise HTTPException(status_code=404, detail=f"Task with id {task_id} not found")
    return task

@app.post("/register", response_model=User, status_code=201)
def register(
    user: UserCreate, 
    session: Session = Depends(get_session)
    ):
    """Register a new user"""
    # Check if user exists
    existing_user = user_repository.get_by_username(user.username, session)
    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Username already registered"
        )
    
    # Create user
    new_user = user_repository.create(user, session)
    return new_user

@app.post("/login", response_model=Token)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    session: Session = Depends(get_session)
):
    """Login and get access token"""
    # Get user
    user = user_repository.get_by_username(form_data.username, session)
    if not user:
        raise HTTPException(
            status_code=401,
            detail="Incorrect username or password"
        )
    # Verify password
    if not verify_password(form_data.password, user.password_hash):
        raise HTTPException(
            status_code=401,
            detail="Incorrect username or password"
        )
    
    # Create token
    access_token = create_access_token(
        data={"sub": user.username, "user_id": user.id},
        expires_delta=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    
    return {"access_token": access_token, "token_type": "bearer"}
    
@app.post("/tasks", response_model=Task, status_code=201)
def create_task(
    task: TaskCreate, 
    session: Session = Depends(get_session),
    current_user = Depends(get_current_user_from_token)
    ):
    """יוצר משימה חדשה"""
    return task_repository.create(task, session)

@app.put("/tasks/{task_id}", response_model=Task)
def update_task(
    task_id: int, 
    task: TaskUpdate, 
    session: Session = Depends(get_session),
    current_user = Depends(get_current_user_from_token)
    ):
    updated_task = task_repository.update(task_id, task, session)
    if not updated_task:
        raise HTTPException(status_code=404, detail=f"Task with id {task_id} not found")
    return updated_task

@app.delete("/tasks/{task_id}")
def delete_task(
    task_id: int, 
    session: Session = Depends(get_session),
    current_user = Depends(get_current_user_from_token)
    ):
    success = task_repository.delete(task_id, session)
    if not success:
        raise HTTPException(status_code=404, detail=f"Task with id {task_id} not found")
    return {"message": f"Task {task_id} deleted successfully"}