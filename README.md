# Task Manager API

Full-stack task management system with FastAPI backend, Streamlit frontend, Redis-backed async worker, JWT authentication, and **Google OAuth login**.

**Author:** Hadar Tzemach  
**Course:** EASS-HIT-PART-A-2025-CLASS-VIII  
**Submission:** EX3 - February 10, 2026

---

## ✨ Features

- 🔐 **Google OAuth Login** - Seamless authentication with Google accounts
- 🔒 **JWT Authentication** - Secure session management with bcrypt password hashing
- ✅ **CRUD Operations** - Full task management (Create, Read, Update, Delete)
- 📅 **Advanced Tasks** - Due dates, recurring tasks, favorites, completion tracking
- 🤖 **AI-Powered Descriptions** - Template-based task description generation
- 🔄 **Async Worker** - Background analytics with Redis idempotency and bounded concurrency
- 📊 **Analytics** - Weekly statistics and daily productivity metrics
- 🐳 **Docker Compose** - Full orchestration with 4 microservices
- 🎨 **Light Theme UI** - Clean, modern Streamlit interface
- 🛡️ **Security Headers** - OWASP-aligned protection (CSP, HSTS, X-Frame-Options)
- ⚡ **Rate Limiting** - API protection with SlowAPI
- ✅ **Comprehensive Tests** - pytest with async support (8/8 passing)

---

## 🛠️ Tech Stack

- **Backend:** FastAPI 0.121+, SQLModel, JWT, OAuth2
- **Frontend:** Streamlit 1.51+
- **Database:** SQLite with SQLModel ORM
- **Cache/Queue:** Redis 7
- **Security:** bcrypt, python-jose, authlib, itsdangerous
- **AI:** Anthropic Claude (optional)
- **Testing:** pytest, pytest-asyncio
- **Orchestration:** Docker Compose
- **Python:** 3.12+

---

## 🚀 Quick Start

### Prerequisites

- Python 3.12+
- Docker Desktop
- Google Cloud account (for OAuth)

### 🔐 Google OAuth Setup

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing
3. Enable **OAuth consent screen** (External)
4. Create **OAuth 2.0 credentials** (Web application)
5. Add authorized redirect URI: `http://localhost:8000/auth/google/callback`
6. Copy **Client ID** and **Client Secret**

### 📝 Environment Variables

Create a `.env` file in the root directory:
```env
GOOGLE_CLIENT_ID=your-client-id.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=your-client-secret
ANTHROPIC_API_KEY=  # Optional for AI features
```

**⚠️ Important:** Never commit `.env` to git! It contains sensitive credentials.

### 🐳 Docker Compose (Recommended)
```bash
# Start all services
docker compose up --build

# Access:
# - Frontend: http://localhost:8501
# - API Docs: http://localhost:8000/docs
# - API: http://localhost:8000

# Stop services
docker compose down
```

### 💻 Local Development
```bash
# Install dependencies
pip install uv
uv sync

# Run API
uv run uvicorn app.main:app --reload

# Run Frontend (in another terminal)
uv run streamlit run frontend.py

# Run Tests
uv run pytest
```

---

## 📁 Project Structure
```
task-manager-api/
├── app/
│   ├── main.py              # FastAPI application
│   ├── models.py            # Pydantic models
│   ├── database.py          # SQLModel database
│   ├── auth.py              # JWT authentication
│   ├── oauth.py             # Google OAuth integration
│   ├── ai.py                # AI task enhancement
│   ├── security_headers.py  # OWASP security headers
│   └── rate_limiter.py      # Rate limiting
├── scripts/
│   ├── refresh.py           # Async worker logic
│   ├── worker.py            # Worker entry point
│   └── demo.sh              # Demo script
├── tests/
│   ├── test_auth.py         # Auth tests
│   ├── test_tasks.py        # CRUD tests
│   └── test_worker.py       # Worker tests (8/8 passing)
├── docs/
│   ├── EX3-notes.md         # Architecture & Redis trace
│   └── runbooks/
│       └── compose.md       # Docker orchestration guide
├── frontend.py              # Streamlit UI
├── docker-compose.yml       # Service orchestration
├── Dockerfile               # API/Worker image
├── Dockerfile.frontend      # Frontend image
└── pyproject.toml           # Dependencies
```

---

## 📚 Documentation

- **Architecture & Design:** [docs/EX3-notes.md](docs/EX3-notes.md)
- **Docker Compose Guide:** [docs/runbooks/compose.md](docs/runbooks/compose.md)
- **API Documentation:** http://localhost:8000/docs (when running)

---

## 🧪 Testing
```bash
# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov=app

# Run specific test file
uv run pytest tests/test_worker.py -v
```

**Test Results:** 8/8 passing ✅

---

## 🎬 Demo

Run the automated demo script:
```bash
# Make executable (first time only)
chmod +x scripts/demo.sh

# Run demo
./scripts/demo.sh
```

The demo will:
1. ✅ Start all services (API, Redis, Worker, Frontend)
2. ✅ Verify health checks
3. ✅ Show worker analytics
4. ✅ Display Redis cache data
5. ✅ Provide access URLs

---

## 🔒 Security Features

- **Google OAuth 2.0** - Secure third-party authentication
- **JWT Tokens** - Stateless session management with 60-minute expiry
- **bcrypt Password Hashing** - Industry-standard password security
- **Security Headers Middleware:**
  - Content Security Policy (CSP)
  - HTTP Strict Transport Security (HSTS)
  - X-Frame-Options (Clickjacking protection)
  - X-Content-Type-Options (MIME sniffing protection)
- **Rate Limiting** - 5 login attempts per 15 minutes
- **Input Validation** - Pydantic models with strict type checking

---

## 🤖 AI Features

- **Template-Based Enhancement** - Smart task descriptions without API key
- **Anthropic Claude Integration** - Optional AI-powered suggestions
- **Fallback Mode** - Works offline with predefined templates

---

## 🙏 AI Assistance Disclosure

This project was developed with assistance from Claude (Anthropic AI).

### Areas Where AI Helped

1. **Architecture** - Microservices design, Docker Compose, OAuth integration
2. **Implementation** - Async worker, JWT auth, Google OAuth, frontend UI
3. **Security** - OWASP headers, rate limiting, credential management
4. **Testing** - pytest setup, async tests, fixtures
5. **Debugging** - Docker issues, Redis integration, SQLModel configuration
6. **Documentation** - API docs, runbooks, code comments

### Verification Process

All AI-generated code was:
- ✅ Manually reviewed for correctness and security
- ✅ Tested with automated pytest suite (all tests passing)
- ✅ Modified to fit specific project requirements
- ✅ Studied to ensure full comprehension
- ✅ Security-audited (OAuth credentials, JWT handling)

### Learning Outcomes

Through AI-assisted development, I learned:
- OAuth 2.0 implementation and security best practices
- Async Python patterns (asyncio, semaphores, concurrency)
- Redis integration for idempotency and caching
- Docker orchestration with health checks and dependencies
- JWT security implementation and token management
- OWASP security header configuration
- Testing async code with pytest-asyncio

### Limitations

AI had limitations with:
- Environment-specific Windows/Docker issues (manual debugging required)
- Google Cloud Console navigation (required manual setup)
- Business logic decisions (human-designed)
- UI/UX refinement (iterative manual testing)
- Secret rotation procedures (manual execution)

**Conclusion:** AI was a valuable learning tool and productivity accelerator, but human oversight, testing, security review, and decision-making remained essential.

---

## 📊 Project Stats

- **Lines of Code:** ~2,500
- **Tests:** 8/8 passing
- **Services:** 4 (API, Frontend, Redis, Worker)
- **Security Headers:** 8 (OWASP-aligned)
- **Dependencies:** 16 core packages

---

## 📝 License

MIT License - Educational project for EASS-HIT-PART-A-2025-CLASS-VIII course.

---

## 🎓 Acknowledgments

- Course Sessions 07-12
- FastAPI and Streamlit communities
- Anthropic Claude for AI development assistance
- Google Cloud Platform for OAuth services