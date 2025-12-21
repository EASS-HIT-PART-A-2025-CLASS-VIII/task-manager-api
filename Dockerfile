FROM python:3.12-slim

WORKDIR /app

# Copy files
COPY pyproject.toml .
COPY app/ ./app/

# Install uv and dependencies
RUN pip install uv
RUN uv sync

# Expose port
EXPOSE 8000

# Run the server
CMD ["uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]