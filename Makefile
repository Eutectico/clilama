.PHONY: help install dev test lint format clean docker-build docker-run docker-clean

help:
	@echo "clilama - Development Commands"
	@echo ""
	@echo "Local Development:"
	@echo "  make install      - Install dependencies"
	@echo "  make dev          - Install in development mode"
	@echo "  make test         - Run tests"
	@echo "  make lint         - Run linters"
	@echo "  make format       - Format code"
	@echo "  make clean        - Clean build artifacts"
	@echo ""
	@echo "Docker:"
	@echo "  make docker-build      - Build Docker image (CPU)"
	@echo "  make docker-build-gpu  - Build Docker image (GPU)"
	@echo "  make docker-run        - Run clilama in Docker"
	@echo "  make docker-shell      - Open shell in Docker container"
	@echo "  make docker-clean      - Remove Docker images and volumes"
	@echo ""
	@echo "Quick Start:"
	@echo "  make dev                         - Setup for local development"
	@echo "  make docker-build && make docker-run ARGS=\"models list\"  - Docker setup"

# Local Development
install:
	pip install -e .

dev:
	pip install -e ".[dev]"

test:
	pytest

lint:
	ruff check src/ tests/
	mypy src/

format:
	black src/ tests/
	ruff check --fix src/ tests/

clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info
	rm -rf .pytest_cache/
	rm -rf .coverage
	rm -rf htmlcov/
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

# Docker
docker-build:
	docker build -t clilama:latest .

docker-build-gpu:
	docker build -f Dockerfile.gpu -t clilama:gpu .

docker-run:
	docker run --rm -it \
		-v clilama-models:/root/.clilama/models \
		clilama:latest $(ARGS)

docker-run-gpu:
	docker run --rm -it \
		--gpus all \
		-v clilama-models:/root/.clilama/models \
		clilama:gpu $(ARGS)

docker-shell:
	docker run --rm -it \
		-v clilama-models:/root/.clilama/models \
		--entrypoint /bin/bash \
		clilama:latest

docker-compose-up:
	docker-compose run --rm clilama-cpu $(ARGS)

docker-compose-gpu:
	docker-compose --profile gpu run --rm clilama-gpu $(ARGS)

docker-clean:
	docker rmi clilama:latest clilama:gpu 2>/dev/null || true
	docker volume rm clilama-models 2>/dev/null || true

# Model Management (Docker)
docker-models-list:
	docker run --rm -it \
		-v clilama-models:/root/.clilama/models \
		clilama:latest models list

docker-models-info:
	docker run --rm -it \
		-v clilama-models:/root/.clilama/models \
		clilama:latest models info

docker-install-tinylama:
	docker run --rm -it \
		-v clilama-models:/root/.clilama/models \
		clilama:latest models install \
		https://huggingface.co/TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF/resolve/main/tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf \
		--name tinylama

# Quick test
docker-test:
	@echo "Building Docker image..."
	@make docker-build
	@echo "\nInstalling test model..."
	@make docker-install-tinylama
	@echo "\nTesting model..."
	@docker run --rm -it \
		-v clilama-models:/root/.clilama/models \
		clilama:latest run tinylama "Write a haiku about Docker"
