FROM python:3.14-slim

# Copy uv directly from the official image (much faster than pip install)
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

# Copy dependency files first to leverage Docker layer caching
COPY pyproject.toml uv.lock ./

# Install dependencies without installing the project itself yet
RUN uv sync --frozen --no-install-project

# Copy the rest of your application code
COPY . .

EXPOSE 50051

# Use 'uv run' to automatically execute your script inside the correct environment
CMD ["uv", "run", "python", "main.py"]