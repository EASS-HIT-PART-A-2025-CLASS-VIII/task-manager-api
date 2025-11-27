FROM python:3.12-slim

WORKDIR /app

# העתק קבצים
COPY pyproject.toml .
COPY app/ ./app/

# התקן uv והתקן dependencies
RUN pip install uv
RUN uv sync

# הרץ את השרת
CMD ["uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]