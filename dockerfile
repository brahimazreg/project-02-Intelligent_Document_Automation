FROM python:3.11-slim

# Install Tesseract OCR and supported language data
RUN apt-get update && apt-get install -y --no-install-recommends \
    tesseract-ocr \
    tesseract-ocr-eng \
    tesseract-ocr-fra \
    tesseract-ocr-ara \
    && rm -rf /var/lib/apt/lists/*

# Set the working directory
WORKDIR /app

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Copy dependency definitions
COPY pyproject.toml uv.lock ./

# Install production dependencies
RUN uv sync --frozen --no-dev --no-install-project

# Copy application files
COPY app.py ./
COPY src/ ./src/

# Make the virtual environment available
ENV PATH="/app/.venv/bin:$PATH"

# Default port
EXPOSE 8000
