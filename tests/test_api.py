import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.repository import task_repository


@pytest.fixture(autouse=True)
def reset_repository():
    """מנקה את הנתונים לפני כל בדיקה"""
    task_repository.tasks.clear()
    task_repository.next_id = 1
    yield


client = TestClient(app)


def test_read_root():
    """בדיקה שהשרת עונה על /"""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to Task Manager API",
        "docs": "/docs"
    }


def test_create_task():
    """בדיקה ליצירת משימה חדשה"""
    task_data = {
        "title": "לקנות חלב",
        "description": "בקניון",
        "completed": False
    }
    
    response = client.post("/tasks", json=task_data)
    
    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["title"] == "לקנות חלב"
    assert data["description"] == "בקניון"
    assert data["completed"] is False
    assert "created_at" in data


def test_get_all_tasks():
    """בדיקה לקבלת כל המשימות"""
    # יצירת שתי משימות
    client.post("/tasks", json={"title": "משימה 1", "completed": False})
    client.post("/tasks", json={"title": "משימה 2", "completed": True})
    
    # קבלת כל המשימות
    response = client.get("/tasks")
    
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["title"] == "משימה 1"
    assert data[1]["title"] == "משימה 2"


def test_get_task_by_id():
    """בדיקה לקבלת משימה ספציפית"""
    # יצירת משימה
    create_response = client.post("/tasks", json={"title": "test", "completed": False})
    task_id = create_response.json()["id"]
    
    # קבלת המשימה
    response = client.get(f"/tasks/{task_id}")
    
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == task_id
    assert data["title"] == "test"


def test_get_task_not_found():
    """בדיקה שמשימה לא קיימת מחזירה 404"""
    response = client.get("/tasks/999")
    
    assert response.status_code == 404
    assert "not found" in response.json()["detail"]


def test_update_task():
    """בדיקה לעדכון משימה"""
    # יצירת משימה
    create_response = client.post("/tasks", json={
        "title": "משימה ישנה",
        "completed": False
    })
    task_id = create_response.json()["id"]
    
    # עדכון המשימה
    update_data = {"completed": True}
    response = client.put(f"/tasks/{task_id}", json=update_data)
    
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "משימה ישנה"  # לא השתנה
    assert data["completed"] is True  # השתנה!


def test_update_task_not_found():
    """בדיקה שעדכון משימה לא קיימת מחזיר 404"""
    response = client.put("/tasks/999", json = {"completed": True})
    
    assert response.status_code == 404


def test_delete_task():
    """בדיקה למחיקת משימה"""
    # יצירת משימה
    create_response = client.post("/tasks", json={"title": "למחיקה", "completed": False})
    task_id = create_response.json()["id"]
    
    # מחיקת המשימה
    response = client.delete(f"/tasks/{task_id}")
    
    assert response.status_code == 200
    assert "deleted successfully" in response.json()["message"]
    
    # וידוא שהמשימה נמחקה
    get_response = client.get(f"/tasks/{task_id}")
    assert get_response.status_code == 404


def test_delete_task_not_found():
    """בדיקה שמחיקת משימה לא קיימת מחזירה 404"""
    response = client.delete("/tasks/999")
    
    assert response.status_code == 404