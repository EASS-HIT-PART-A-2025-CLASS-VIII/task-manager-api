FROM python:3.12-slim

WORKDIR /app

# Copy project files
COPY pyproject.toml .
COPY app/ ./app/
COPY scripts/ ./scripts/

# Install dependencies
RUN pip install uv
RUN uv sync

# Run the API
CMD ["uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]