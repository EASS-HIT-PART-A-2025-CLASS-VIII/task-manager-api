# Docker Compose Runbook

## Quick Start

### Prerequisites

- Docker Desktop installed and running
- Git repository cloned
- Port 8000, 8501, 6379 available

### Launch All Services
```bash
# Start all services
docker compose up

# Start in background (detached mode)
docker compose up -d

# Rebuild and start
docker compose up --build
```

**Expected Output:**
```
✔ Container task-manager-api-redis-1     Running
✔ Container task-manager-api-api-1       Running
✔ Container task-manager-api-worker-1    Running
✔ Container task-manager-api-frontend-1  Running
```

---

## Service URLs

| Service | URL | Description |
|---------|-----|-------------|
| Frontend | http://localhost:8501 | Streamlit UI |
| API | http://localhost:8000 | FastAPI backend |
| API Docs | http://localhost:8000/docs | Swagger UI |
| Redis | localhost:6379 | Redis server |

---

## Service Health Checks

### 1. Check Redis
```bash
# Using docker compose
docker compose exec redis redis-cli ping
# Expected: PONG

# Check Redis keys
docker compose exec redis redis-cli KEYS "*"
```

### 2. Check API
```bash
# Health endpoint
curl http://localhost:8000/health
# Expected: {"status":"healthy"}

# Test authentication
curl -X POST http://localhost:8000/token \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=testuser&password=testpass"
```

### 3. Check Frontend
```bash
# Open in browser
open http://localhost:8501

# Or check logs
docker compose logs frontend
```

### 4. Check Worker
```bash
# View worker logs
docker compose logs -f worker

# Expected output:
# 🚀 Starting Task Analytics Refresh Worker...
# ✅ Connected to Redis
# 📊 Calculating weekly stats...
```

---

## Common Operations

### View Logs
```bash
# All services
docker compose logs

# Specific service
docker compose logs api
docker compose logs worker

# Follow logs (real-time)
docker compose logs -f worker

# Last 100 lines
docker compose logs --tail=100
```

### Restart Services
```bash
# Restart all
docker compose restart

# Restart specific service
docker compose restart worker
docker compose restart api
```

### Stop Services
```bash
# Stop all services
docker compose down

# Stop and remove volumes
docker compose down -v

# Stop but keep containers
docker compose stop
```

### Execute Commands in Containers
```bash
# Run pytest in API container
docker compose exec api uv run pytest

# Access Python shell in worker
docker compose exec worker uv run python

# View files in container
docker compose exec api ls -la /app
```

---

## Rate Limit Headers

The API includes rate limiting. Check headers:
```bash
curl -I http://localhost:8000/tasks \
  -H "Authorization: Bearer YOUR_TOKEN"

# Look for:
# X-RateLimit-Limit: 100
# X-RateLimit-Remaining: 99
# X-RateLimit-Reset: 1234567890
```

---

## Running Tests

### In Docker
```bash
# Run all tests
docker compose exec api uv run pytest

# Run specific test file
docker compose exec api uv run pytest tests/test_auth.py

# Run with coverage
docker compose exec api uv run pytest --cov=app

# Run worker tests
docker compose exec worker uv run pytest tests/test_worker.py -v
```

### Locally (without Docker)
```bash
# Start only Redis
docker compose up -d redis

# Run tests locally
uv run pytest

# Run specific tests
uv run pytest tests/test_worker.py -v -k "asyncio"
```

---

## Troubleshooting

### Issue: Port Already in Use

**Error:**
```
Error: bind: address already in use
```

**Solution:**
```bash
# Check what's using the port
lsof -i :8000
lsof -i :8501
lsof -i :6379

# Kill the process or change port in docker-compose.yml
```

---

### Issue: Redis Connection Failed

**Error:**
```
redis.exceptions.ConnectionError: Error 111 connecting to localhost:6379
```

**Solution:**
```bash
# Check Redis is running
docker compose ps redis

# Restart Redis
docker compose restart redis

# Check Redis logs
docker compose logs redis
```

---

### Issue: Worker Keeps Restarting

**Check Logs:**
```bash
docker compose logs worker
```

**Common Causes:**
1. Missing dependencies → Rebuild: `docker compose up --build`
2. Redis not ready → Wait for Redis healthcheck
3. Code error → Check logs for Python traceback

**Solution:**
```bash
# Rebuild worker
docker compose up --build worker

# Check Redis health
docker compose exec redis redis-cli ping
```

---

### Issue: Frontend Shows "Connection Error"

**Check:**
1. API is running: `docker compose ps api`
2. API URL correct: Should be `http://api:8000` in Docker
3. Check frontend logs: `docker compose logs frontend`

**Solution:**
```bash
# Restart frontend
docker compose restart frontend

# Check API health
curl http://localhost:8000/health
```

---

### Issue: Database Not Persisting

**Check Volume:**
```bash
# List volumes
docker volume ls | grep task-manager

# Inspect volume
docker volume inspect task-manager-api_redis-data
```

**Solution:**
```bash
# tasks.db is mounted from host - check file exists
ls -la tasks.db

# If missing, recreate:
touch tasks.db
docker compose restart api
```

---

## Maintenance

### Backup Database
```bash
# Copy database from container
docker compose cp api:/app/tasks.db ./backup_tasks.db

# Or use mounted volume
cp tasks.db backup_tasks_$(date +%Y%m%d).db
```

### Clean Up
```bash
# Remove stopped containers
docker compose down

# Remove volumes (WARNING: deletes data!)
docker compose down -v

# Remove images
docker compose down --rmi all

# Full cleanup
docker compose down -v --rmi all --remove-orphans
```

### Update Dependencies
```bash
# Update pyproject.toml locally
# Then rebuild:
docker compose up --build

# Or update in container:
docker compose exec api uv add package-name
docker compose up --build api
```

---

## Monitoring

### Check Container Stats
```bash
# Real-time stats
docker stats

# Specific service
docker stats task-manager-api-worker-1
```

### Check Disk Usage
```bash
# Docker disk usage
docker system df

# Volume size
docker volume ls
docker system df -v
```

### Worker Analytics Output
```bash
# Check output directory
ls -la output/

# View latest analytics
cat output/analytics_*.json | jq .

# Watch for new files
watch -n 5 'ls -lht output/ | head'
```

---

## Production Considerations

**⚠️ This setup is for LOCAL DEVELOPMENT ONLY**

For production, consider:

1. **Database:** Switch to PostgreSQL
2. **Secrets:** Use Docker secrets or external secret manager
3. **Networking:** Use reverse proxy (nginx/traefik)
4. **Monitoring:** Add Prometheus + Grafana
5. **Logging:** Centralized logging (ELK stack)
6. **Scaling:** Use Docker Swarm or Kubernetes
7. **SSL/TLS:** Enable HTTPS
8. **Backups:** Automated database backups

---

## CI/CD Integration

### GitHub Actions Example
```yaml
name: Test

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Run tests
        run: |
          docker compose up -d redis
          docker compose run api uv run pytest
```

---

## Additional Resources

- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [Docker Best Practices](https://docs.docker.com/develop/dev-best-practices/)
- [Compose File Reference](https://docs.docker.com/compose/compose-file/)

---

**Last Updated:** January 14, 2026