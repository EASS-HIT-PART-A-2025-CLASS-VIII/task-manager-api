# Task Manager API

Simple REST API for managing tasks with Streamlit frontend, built with FastAPI and Pydantic.

## Features

### Backend (FastAPI)
- ✅ Full CRUD operations for tasks
- ✅ In-memory data storage
- ✅ Automatic API documentation with Swagger UI
- ✅ Input validation with Pydantic
- ✅ Comprehensive test suite with pytest
- ✅ Docker support for containerized deployment

### Frontend (Streamlit)
- ✅ User-friendly web interface
- ✅ Task management (Create, Read, Update, Delete)
- ✅ Favorites feature for important tasks ⭐
- ✅ Tabs for Active/Completed tasks
- ✅ Edit functionality with inline forms
- ✅ Form validation
- ✅ Real-time updates

## Tech Stack

- **Backend Framework:** FastAPI 0.115+
- **Frontend Framework:** Streamlit 1.51+
- **Validation:** Pydantic 2.10+
- **Testing:** pytest 8.3+
- **HTTP Client:** Requests 2.32+
- **Package Manager:** uv
- **Python:** 3.12+
- **Containerization:** Docker

## Project Structure
```
task-manager-api/
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI application and endpoints
│   ├── models.py        # Pydantic schemas (TaskCreate, TaskUpdate, Task)
│   └── repository.py    # In-memory data layer
├── tests/
│   ├── __init__.py
│   └── test_api.py      # API tests with TestClient
├── frontend.py          # Streamlit frontend interface
├── Dockerfile           # Docker container configuration
├── README.md
└── pyproject.toml
```

## Installation

### Prerequisites

- Python 3.12 or higher
- [uv](https://github.com/astral-sh/uv) package manager
- Docker (optional, for containerized deployment)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/EASS-HIT-PART-A-2025-CLASS-VIII/task-manager-api.git
cd task-manager-api
```

2. Install dependencies with uv:
```bash
uv sync
```

This will create a virtual environment and install all required packages.

## Running the Application

### Running the Backend API

Start the development server:
```bash
uv run uvicorn app.main:app --reload
```

The API will be available at:
- **API Base:** http://localhost:8000
- **Interactive Docs (Swagger UI):** http://localhost:8000/docs
- **Alternative Docs (ReDoc):** http://localhost:8000/redoc

### Running the Frontend

#### Terminal 1 - Start Backend:
```bash
uv run uvicorn app.main:app --reload
```

#### Terminal 2 - Start Frontend:
```bash
uv run streamlit run frontend.py
```

The frontend will be available at:
- **Streamlit UI:** http://localhost:8501

### Docker Deployment

Build the Docker image:
```bash
docker build -t task-manager .
```

Run the container:
```bash
docker run -p 8000:8000 task-manager
```

Access the API at http://localhost:8000/docs

## Frontend Features

The Streamlit frontend provides a comprehensive task management interface:

### Core Features
- ➕ **Add Task** - Create new tasks with title and optional description
- 📋 **View Tasks** - See all tasks organized in tabs
- ✏️ **Edit** - Modify task title and description inline
- ✅ **Complete** - Mark tasks as done with checkbox
- 🗑️ **Delete** - Remove tasks with confirmation

### Organization
- **Active Tab** - Shows incomplete tasks
- **Completed Tab** - Shows finished tasks with strikethrough
- **Favorites Section** - Special area at the top for starred tasks

### Extra Feature: Favorites ⭐

Tasks can be marked as favorites for quick access:
- Click ☆ (empty star) to add a task to favorites
- Favorite tasks appear in a dedicated "Favorites" section at the top
- Click ⭐ (filled star) to remove from favorites
- Favorites are shown above the regular task tabs

### Form Validation
- ⚠️ Title is required (cannot be empty)
- ✅ Success messages after adding tasks
- 🔄 Automatic page refresh after actions

## API Endpoints

### Tasks

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Welcome message and API info |
| GET | `/tasks` | Get all tasks |
| GET | `/tasks/{id}` | Get a specific task by ID |
| POST | `/tasks` | Create a new task |
| PUT | `/tasks/{id}` | Update an existing task (partial updates supported) |
| DELETE | `/tasks/{id}` | Delete a task |

### Request/Response Examples

#### Create a task:
```bash
curl -X POST "http://localhost:8000/tasks" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Buy milk",
    "description": "From the store",
    "completed": false,
    "favorite": false
  }'
```

**Response:**
```json
{
  "id": 1,
  "title": "Buy milk",
  "description": "From the store",
  "completed": false,
  "favorite": false,
  "created_at": "2025-12-16T14:30:00.123456"
}
```

#### Get all tasks:
```bash
curl http://localhost:8000/tasks
```

**Response:**
```json
[
  {
    "id": 1,
    "title": "Buy milk",
    "description": "From the store",
    "completed": false,
    "favorite": false,
    "created_at": "2025-12-16T14:30:00.123456"
  }
]
```

#### Update a task (partial update):
```bash
curl -X PUT "http://localhost:8000/tasks/1" \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'
```

**Response:**
```json
{
  "id": 1,
  "title": "Buy milk",
  "description": "From the store",
  "completed": true,
  "favorite": false,
  "created_at": "2025-12-16T14:30:00.123456"
}
```

#### Toggle favorite:
```bash
curl -X PUT "http://localhost:8000/tasks/1" \
  -H "Content-Type: application/json" \
  -d '{"favorite": true}'
```

#### Delete a task:
```bash
curl -X DELETE "http://localhost:8000/tasks/1"
```

**Response:**
```json
{
  "message": "Task 1 deleted successfully"
}
```

## Running Tests

Execute the test suite:
```bash
uv run pytest
```

Run tests with verbose output:
```bash
uv run pytest -v
```

Run tests with coverage report:
```bash
uv run pytest --cov=app --cov-report=term-missing
```

### Test Coverage

The test suite includes 10 comprehensive tests covering:
- ✅ Root endpoint validation
- ✅ Task creation with proper validation
- ✅ Retrieving all tasks
- ✅ Retrieving individual tasks by ID
- ✅ Update operations (partial updates)
- ✅ Delete operations
- ✅ Error handling (404 responses for non-existent resources)
- ✅ Data isolation between tests using fixtures

All tests use FastAPI's TestClient for realistic API testing without requiring a running server.

## Data Storage

### In-Memory Storage

Currently, the application uses in-memory storage (Python dictionary). This means:
- ⚠️ Data is lost when the server restarts
- ✅ Fast and simple for development and testing
- ✅ No database setup required
- 🔄 Perfect for demonstrations and quick prototyping

## Development Notes

### Completed Exercises

#### EX1 - Basic REST API ✅
- FastAPI backend with CRUD operations
- Pydantic models for validation
- In-memory data storage
- Comprehensive test suite
- Swagger documentation
- Docker containerization

#### EX2 - Streamlit Frontend ✅
- Interactive web interface
- Favorites feature (⭐ extra functionality)
- Tabs for task organization
- Inline editing capability
- Form validation
- Real-time synchronization with API

## Troubleshooting

### Server won't start
- Ensure port 8000 is not already in use
- Check that all dependencies are installed: `uv sync`
- Verify Python version: `python --version` (should be 3.12+)

### Frontend issues
- Ensure backend is running first (port 8000)
- Check API_URL in frontend.py matches backend location
- Verify Streamlit is installed: `uv sync`

### Tests failing
- Ensure server is NOT running when executing tests
- Check for typos in model field names
- Run tests with verbose flag: `pytest -v`

### Docker issues
- Ensure Docker Desktop is running
- Check Dockerfile name (capital D, no extension)
- Verify image built successfully: `docker images | grep task-manager`

## AI Assistance

This project was developed with assistance from Claude (Anthropic AI). The development process involved:
- API design and implementation
- Frontend development with Streamlit
- Testing strategy
- Documentation
- Debugging and problem-solving

## Author

**Hadar Tzemach**

## License

Educational project for EASS-HIT-PART-A-2025-CLASS-VIII course.