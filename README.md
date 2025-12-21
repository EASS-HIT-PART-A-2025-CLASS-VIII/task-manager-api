# Task Manager API

Simple REST API for managing tasks, built with FastAPI and Pydantic.

## Features

- ✅ Full CRUD operations for tasks
- ✅ In-memory data storage (upgradeable to SQLite)
- ✅ Automatic API documentation with Swagger UI
- ✅ Input validation with Pydantic
- ✅ Comprehensive test suite with pytest
- ✅ Docker support for containerized deployment
- ✅ Streamlit frontend interface
- ✅ Favorites feature for important tasks

## Tech Stack

- **Framework:** FastAPI 0.115+
- **Validation:** Pydantic 2.10+
- **Testing:** pytest 8.3+
- **Package Manager:** uv
- **Python:** 3.12+
- **Containerization:** Docker
- **Frontend:** Streamlit 1.51+
- **HTTP Client:** Requests 2.32+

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
git clone <your-repo-url>
cd task-manager-api
```

2. Install dependencies with uv:
```bash
uv sync
```

This will create a virtual environment and install all required packages.

## Running the API

### Option 1: Local Development (with uv)

Start the development server:
```bash
uv run uvicorn app.main:app --reload
```

The `--reload` flag enables auto-restart when code changes.

### Option 2: With Docker

Build the Docker image:
```bash
docker build -t task-manager .
```

Run the container:
```bash
docker run -p 8000:8000 task-manager
```

To stop the container, press `Ctrl+C`.

### Accessing the API

The API will be available at:
- **API Base:** http://localhost:8000
- **Interactive Docs (Swagger UI):** http://localhost:8000/docs
- **Alternative Docs (ReDoc):** http://localhost:8000/redoc
- **OpenAPI Schema:** http://localhost:8000/openapi.json

## Running the Frontend

### Step 1: Start the API first
```bash
uv run uvicorn app.main:app --reload
```

### Step 2: In a new terminal, start Streamlit
```bash
uv run streamlit run frontend.py
```

### Step 3: Open in browser
```
http://localhost:8501
```

## Frontend Features

The Streamlit frontend provides a user-friendly interface:

- ➕ **Add Task** - Create new tasks with title and description
- 📋 **View Tasks** - See all tasks organized in tabs (Active / Completed)
- ⭐ **Favorites** - Mark important tasks as favorites (shown at top)
- ✏️ **Edit** - Modify task title and description
- 🗑️ **Delete** - Remove tasks
- ✅ **Complete** - Mark tasks as done with checkbox

### Extra Feature: Favorites ⭐

Tasks can be marked as favorites for quick access:
- Click ☆ to add a task to favorites
- Favorite tasks appear in a special "Favorites" section at the top
- Click ⭐ to remove from favorites

## API Endpoints

### Tasks

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Welcome message and API info |
| GET | `/tasks` | Get all tasks |
| GET | `/tasks/{id}` | Get a specific task by ID |
| POST | `/tasks` | Create a new task |
| PUT | `/tasks/{id}` | Update an existing task |
| DELETE | `/tasks/{id}` | Delete a task |

### Request/Response Examples

#### Create a task:
```bash
curl -X POST "http://localhost:8000/tasks" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Buy milk",
    "description": "From the store",
    "completed": false
  }'
```

**Response:**
```json
{
  "id": 1,
  "title": "Buy milk",
  "description": "From the store",
  "completed": false,
  "created_at": "2025-11-25T14:30:00.123456"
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
    "created_at": "2025-11-25T14:30:00.123456"
  }
]
```

#### Update a task:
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
  "created_at": "2025-11-25T14:30:00.123456"
}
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

## Development Notes

### In-Memory Storage

Currently, the application uses in-memory storage (Python dictionary). This means:
- ⚠️ Data is lost when the server restarts
- ✅ Fast and simple for development and testing
- ✅ No database setup required
- 🔄 Will be upgraded to SQLite in future exercises (EX3)

## AI Assistance

This project was developed with assistance from Claude (Anthropic AI). The development process involved iterative learning and debugging.

### Server won't start
- Ensure port 8000 is not already in use
- Check that all dependencies are installed: `uv sync`
- Verify Python version: `python --version` (should be 3.12+)

### Tests failing
- Ensure server is NOT running when executing tests
- Check for typos in model field names (common: `created_at` vs `create_at`)
- Run tests with verbose flag to see detailed errors: `pytest -v`

### Docker issues
- Ensure Docker Desktop is running
- Check Dockerfile name (capital D, no extension)
- Verify image built successfully: `docker images | grep task-manager`

## Author

**[Hadar Tzemach Harazi]** 