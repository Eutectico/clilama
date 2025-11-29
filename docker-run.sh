#!/bin/bash
# Helper script to run clilama in Docker

set -e

IMAGE_NAME="clilama:latest"
CONTAINER_NAME="clilama-run"
MODELS_VOLUME="clilama-models"

# Parse command line arguments
if [ "$1" = "--gpu" ]; then
    IMAGE_NAME="clilama:gpu"
    GPU_FLAG="--gpus all"
    shift
else
    GPU_FLAG=""
fi

# Build image if it doesn't exist
if ! docker image inspect "$IMAGE_NAME" >/dev/null 2>&1; then
    echo "Building Docker image..."
    if [ "$GPU_FLAG" = "--gpus all" ]; then
        docker build -f Dockerfile.gpu -t "$IMAGE_NAME" .
    else
        docker build -t "$IMAGE_NAME" .
    fi
fi

# Remove existing container if it exists
docker rm -f "$CONTAINER_NAME" 2>/dev/null || true

# Run clilama with arguments
docker run --rm -it \
    $GPU_FLAG \
    --name "$CONTAINER_NAME" \
    -v "$MODELS_VOLUME":/root/.clilama/models \
    "$IMAGE_NAME" \
    "$@"
