FROM python:3.12.9-slim
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

# Copy dependency files first (changes rarely)
COPY pyproject.toml uv.lock ./

# Install only the dependencies (no dev packages, project itself comes later)
RUN uv sync --locked --no-dev --no-install-project

# Copy application code (changes often)
COPY src ./src
COPY api ./api
COPY README.md ./

# Now install the project itself
RUN uv sync --locked --no-dev

# Start the API server when the container launches
CMD ["uv", "run", "--no-sync", "uvicorn", "api.fast:app", "--host", "0.0.0.0", "--port", "8080"]
