FROM python:3.11-slim

# Install system dependencies for llama-cpp-python
RUN apt-get update && apt-get install -y \
    build-essential \
    cmake \
    git \
    wget \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy project files
COPY pyproject.toml .
COPY src/ src/
COPY README.md .
COPY CLAUDE.md .

# Install Python dependencies
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -e .

# Create models directory
RUN mkdir -p /root/.clilama/models

# Set environment variables
ENV CLILAMA_MODELS_DIR=/root/.clilama/models
ENV PYTHONUNBUFFERED=1

# Expose no ports (CLI application)

# Entry point
ENTRYPOINT ["clilama"]
CMD ["--help"]
