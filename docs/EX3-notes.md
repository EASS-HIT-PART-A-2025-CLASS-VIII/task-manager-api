# EX3 - Full-Stack Microservices Final Project

## Project Overview

**Task Manager** - A complete task management system with FastAPI backend, Streamlit frontend, Redis-backed async worker, and JWT authentication.

**Submission Date:** February 10, 2026  
**Student:** [Your Name]

---

## Architecture

### Services

The application consists of **4 microservices**:

1. **API (FastAPI)** - RESTful backend with JWT authentication
2. **Frontend (Streamlit)** - User interface for task management
3. **Redis** - In-memory data store for worker coordination
4. **Worker** - Async analytics worker with bounded concurrency

### Technology Stack

- **Backend:** FastAPI 0.121+, SQLModel, Python 3.12
- **Frontend:** Streamlit 1.51+
- **Database:** SQLite with SQLModel ORM
- **Cache/Queue:** Redis 7
- **Authentication:** JWT with bcrypt password hashing
- **Testing:** pytest, pytest-asyncio
- **Orchestration:** Docker Compose

---

## Key Features

### 1. Authentication & Security (Session 11)

✅ **Hashed Credentials:**
- Passwords hashed using bcrypt
- Stored securely in SQLite database

✅ **JWT Protected Routes:**
- `/tasks` endpoints require valid JWT token
- Token includes user_id and expiration
- Role-based access control implemented

✅ **Security Best Practices:**
- SECRET_KEY stored in environment variables
- Token expiration: 30 minutes
- Password strength validation

**Test Example:**
```python
def test_expired_token():
    # Token expired - should return 401
    response = client.get("/tasks", headers={"Authorization": "Bearer expired_token"})
    assert response.status_code == 401
```

---

### 2. Async Worker (Session 09)

✅ **Bounded Concurrency:**
```python
MAX_CONCURRENT_TASKS = 3
semaphore = asyncio.Semaphore(MAX_CONCURRENT_TASKS)
```

✅ **Retry Logic:**
```python
MAX_RETRIES = 3
RETRY_DELAY = 2  # seconds
```

✅ **Redis-Backed Idempotency:**
```python
async def is_job_running(self, job_id: str) -> bool:
    key = f"job:running:{job_id}"
    return await self.redis.exists(key) > 0
```

**Worker Capabilities:**
- Weekly task statistics calculation
- Daily productivity metrics
- Automatic cleanup and aggregation
- Saves results to Redis and JSON files

**Redis Trace Example:**
```
✅ Connected to Redis
📊 Calculating weekly stats for user all...
📈 Calculating daily productivity for user all...
✅ Saved stats to Redis: stats:user_all
✅ Saved stats to file: output/analytics_20260114_105505.json
🎉 Job weekly_all completed successfully!
```

---

### 3. Docker Compose Orchestration (Session 10)

**Services Configuration:**
```yaml
services:
  redis:
    image: redis:7-alpine
    healthcheck: redis-cli ping
    
  api:
    build: Dockerfile
    depends_on: redis (with health check)
    environment: REDIS_URL
    
  frontend:
    build: Dockerfile.frontend
    depends_on: api
    environment: API_URL
    
  worker:
    command: uv run python scripts/worker.py loop 3600
    depends_on: redis (with health check)
    restart: unless-stopped
```

**Health Checks:**
- Redis: `redis-cli ping` every 5s
- API dependency chain: redis → api → frontend
- Worker dependency: redis → worker

---

## Database Schema

### Tasks Table
```sql
CREATE TABLE tasks (
    id INTEGER PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    description VARCHAR(1000),
    completed BOOLEAN DEFAULT FALSE,
    favorite BOOLEAN DEFAULT FALSE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    due_date DATE,
    due_time TIME,
    recurring VARCHAR(20)
);
```

### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

---

## Testing

### Test Coverage

**Backend Tests (pytest):**
- ✅ Task CRUD operations
- ✅ JWT authentication flow
- ✅ Token validation and expiration
- ✅ Database persistence

**Worker Tests (pytest-asyncio):**
- ✅ Redis connection
- ✅ Idempotency checks
- ✅ Retry mechanism
- ✅ Concurrent job execution
- ✅ TTL expiration

**Test Execution:**
```bash
# Run all tests
uv run pytest

# Run worker tests only
uv run pytest tests/test_worker.py -v -k "asyncio"

# Test results: 8/8 passed
```

---

## Development Workflow

### Local Development

1. **Install dependencies:**
```bash
uv sync
```

2. **Run API:**
```bash
uv run uvicorn app.main:app --reload
```

3. **Run Frontend:**
```bash
uv run streamlit run frontend.py
```

4. **Run Worker (one-shot):**
```bash
uv run python scripts/worker.py once
```

### Docker Compose

1. **Start all services:**
```bash
docker compose up
```

2. **Rebuild after changes:**
```bash
docker compose up --build
```

3. **Stop services:**
```bash
docker compose down
```

4. **View logs:**
```bash
docker compose logs -f worker
```

---

## Enhancement: Analytics Dashboard

**Feature:** Real-time task analytics with async background processing

**Implementation:**
- Worker runs every hour (3600s interval)
- Calculates weekly statistics and daily productivity
- Stores results in Redis (1-hour TTL) and JSON files
- Provides insights without blocking main application

**Benefits:**
- No performance impact on API
- Historical data preserved in JSON
- Fast access via Redis cache
- Automated data aggregation

---

## AI Assistance

This project was developed with AI assistance from Claude (Anthropic). AI was used for:

1. **Architecture Design:**
   - Microservices structure
   - Docker Compose configuration
   - Security implementation patterns

2. **Code Generation:**
   - Async worker implementation
   - JWT authentication setup
   - Frontend UI components

3. **Debugging:**
   - Docker networking issues
   - Async test configuration
   - Database schema design

4. **Documentation:**
   - API documentation
   - Runbook creation
   - Code comments

**Verification Process:**
- All AI-generated code was reviewed and tested locally
- Tests written to validate functionality
- Manual testing of all features
- Code modifications made based on testing results

---

## Lessons Learned

1. **Docker Networking:** Container-to-container communication requires service names, not localhost
2. **Async Testing:** pytest-asyncio requires proper event loop configuration
3. **JWT Security:** Always use environment variables for SECRET_KEY
4. **Worker Patterns:** Idempotency is crucial for reliable background processing
5. **Health Checks:** Proper dependency ordering prevents race conditions

---

## Future Enhancements

1. PostgreSQL migration for production
2. Email notifications for overdue tasks
3. User collaboration features
4. Task categories and tags
5. Mobile app integration
6. Advanced analytics dashboard
7. Export to calendar (iCal format)

---

## References

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Redis Documentation](https://redis.io/docs/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- Course Sessions 07-12

---

**End of EX3 Notes**