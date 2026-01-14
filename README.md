# Task Manager API

Full-stack task management system with FastAPI backend, Streamlit frontend, Redis-backed async worker, and JWT authentication.

**Author:** Hadar Tzemach  
**Course:** EASS-HIT-PART-A-2025-CLASS-VIII  
**Submission:** EX3 - February 10, 2026

---

## Features

- ✅ **JWT Authentication** - Secure user authentication with bcrypt password hashing
- ✅ **CRUD Operations** - Full task management (Create, Read, Update, Delete)
- ✅ **Advanced Tasks** - Due dates, recurring tasks, favorites, completion tracking
- ✅ **Async Worker** - Background analytics with Redis idempotency and bounded concurrency
- ✅ **Analytics** - Weekly statistics and daily productivity metrics
- ✅ **Docker Compose** - Full orchestration with 4 microservices
- ✅ **Dark Theme UI** - Custom Streamlit interface
- ✅ **Rate Limiting** - API protection with SlowAPI
- ✅ **Comprehensive Tests** - pytest with async support

---

## Tech Stack

- **Backend:** FastAPI 0.121+, SQLModel, JWT
- **Frontend:** Streamlit 1.51+
- **Database:** SQLite with SQLModel ORM
- **Cache/Queue:** Redis 7
- **Security:** bcrypt, python-jose
- **Testing:** pytest, pytest-asyncio
- **Orchestration:** Docker Compose
- **Python:** 3.12+

---

## Quick Start

### Prerequisites

- Python 3.12+
- Docker Desktop
- uv package manager

### Local Development
```bash
# Install dependencies
uv sync

# Run API
uv run uvicorn app.main:app --reload

# Run Frontend (in another terminal)
uv run streamlit run frontend.py

# Run Tests
uv run pytest
```

### Docker Compose
```bash
# Start all services
docker compose up

# Access:
# - Frontend: http://localhost:8501
# - API Docs: http://localhost:8000/docs
# - API: http://localhost:8000

# Stop services
docker compose down
```

---

## Project Structure
```
task-manager-api/
├── app/
│   ├── main.py              # FastAPI application
│   ├── models.py            # Pydantic models
│   ├── database.py          # SQLModel database
│   └── auth.py              # JWT authentication
├── scripts/
│   ├── refresh.py           # Async worker logic
│   └── worker.py            # Worker entry point
├── tests/
│   ├── test_auth.py         # Auth tests
│   ├── test_tasks.py        # CRUD tests
│   └── test_worker.py       # Worker tests (8/8 passing)
├── docs/
│   ├── EX3-notes.md         # Architecture docs
│   └── runbooks/
│       └── compose.md       # Docker guide
├── frontend.py              # Streamlit UI
├── docker-compose.yml       # Service orchestration
├── Dockerfile               # API/Worker image
├── Dockerfile.frontend      # Frontend image
└── pyproject.toml           # Dependencies
```

---

## Documentation

- **Architecture & Design:** [docs/EX3-notes.md](docs/EX3-notes.md)
- **Docker Compose Guide:** [docs/runbooks/compose.md](docs/runbooks/compose.md)
- **API Documentation:** http://localhost:8000/docs (when running)

---

## AI Assistance Disclosure

This project was developed with assistance from Claude (Anthropic AI).

### Areas Where AI Helped

1. **Architecture** - Microservices design, Docker Compose, security patterns
2. **Implementation** - Async worker, JWT auth, frontend UI, Docker networking
3. **Testing** - pytest setup, async tests, fixtures
4. **Debugging** - Docker issues, Redis integration, SQLModel configuration
5. **Documentation** - API docs, runbooks, code comments

### Verification Process

All AI-generated code was:
- ✅ Manually reviewed for correctness and security
- ✅ Tested with automated pytest suite (all tests passing)
- ✅ Modified to fit specific project requirements
- ✅ Studied to ensure full comprehension

### Learning Outcomes

Through AI-assisted development, I learned:
- Async Python patterns (asyncio, semaphores, concurrency)
- Redis integration for idempotency and caching
- Docker orchestration with health checks and dependencies
- JWT security implementation and token management
- Testing async code with pytest-asyncio

### Limitations

AI had limitations with:
- Environment-specific WSL/Docker issues (manual debugging required)
- Business logic decisions (human-designed)
- UI/UX refinement (iterative manual testing)
- Database schema evolution (manual management)

**Conclusion:** AI was a valuable learning tool and productivity accelerator, but human oversight, testing, and decision-making remained essential.

---

## License

MIT License - Educational project for EASS-HIT-PART-A-2025-CLASS-VIII course.

---

## Acknowledgments

- Course Sessions 07-12
- FastAPI and Streamlit communities
- Anthropic Claude for AI development assistance