# 🐳 Docker Guide for clilama

This guide explains how to run clilama in Docker containers.

## Quick Start

### Build the Image

```bash
# CPU version (default)
docker build -t clilama:latest .

# GPU version (NVIDIA CUDA)
docker build -f Dockerfile.gpu -t clilama:gpu .
```

### Run with Helper Script

```bash
# Make script executable
chmod +x docker-run.sh

# Run clilama commands
./docker-run.sh models list
./docker-run.sh run tinylama "Hello!"
./docker-run.sh shell tinylama

# With GPU support
./docker-run.sh --gpu run tinylama "Hello!"
```

## Using Docker Compose

### CPU Version

```bash
# Build and run
docker-compose run --rm clilama-cpu models list
docker-compose run --rm clilama-cpu run tinylama "Hello!"

# Interactive shell
docker-compose run --rm clilama-cpu shell tinylama
```

### GPU Version

```bash
# Build and run with GPU
docker-compose --profile gpu run --rm clilama-gpu models list
docker-compose --profile gpu run --rm clilama-gpu run tinylama "Hello!"
```

## Manual Docker Commands

### Basic Usage

```bash
# List models
docker run --rm -it \
  -v clilama-models:/root/.clilama/models \
  clilama:latest models list

# Install a model
docker run --rm -it \
  -v clilama-models:/root/.clilama/models \
  clilama:latest models install \
  https://huggingface.co/TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF/resolve/main/tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf \
  --name tinylama

# Run a prompt
docker run --rm -it \
  -v clilama-models:/root/.clilama/models \
  clilama:latest run tinylama "Write a haiku"

# Interactive shell
docker run --rm -it \
  -v clilama-models:/root/.clilama/models \
  clilama:latest shell tinylama
```

### With GPU Support

```bash
# Requires nvidia-docker or Docker with GPU support
docker run --rm -it \
  --gpus all \
  -v clilama-models:/root/.clilama/models \
  clilama:gpu run tinylama "Hello!"
```

### Piping Input

```bash
# From stdin
echo "Summarize this text" | docker run --rm -i \
  -v clilama-models:/root/.clilama/models \
  clilama:latest run tinylama
```

## Volume Management

### Models Storage

Models are stored in a Docker volume named `clilama-models` to persist across container runs.

```bash
# List volumes
docker volume ls | grep clilama

# Inspect volume
docker volume inspect clilama-models

# Remove volume (deletes all models!)
docker volume rm clilama-models

# Backup models
docker run --rm -v clilama-models:/data -v $(pwd):/backup \
  ubuntu tar czf /backup/clilama-models-backup.tar.gz -C /data .

# Restore models
docker run --rm -v clilama-models:/data -v $(pwd):/backup \
  ubuntu tar xzf /backup/clilama-models-backup.tar.gz -C /data
```

### Using Local Models Directory

Instead of a Docker volume, you can mount a local directory:

```bash
# Create local models directory
mkdir -p ./models

# Run with local directory
docker run --rm -it \
  -v $(pwd)/models:/root/.clilama/models \
  clilama:latest models list
```

## Configuration

### Environment Variables

Pass environment variables to customize behavior:

```bash
docker run --rm -it \
  -v clilama-models:/root/.clilama/models \
  -e CLILAMA_DEFAULT_TEMPERATURE=0.9 \
  -e CLILAMA_DEFAULT_CONTEXT_SIZE=4096 \
  clilama:latest run tinylama "Be creative!"
```

### Using .env File

```bash
# Create .env file
cat > .env <<EOF
CLILAMA_DEFAULT_TEMPERATURE=0.8
CLILAMA_DEFAULT_CONTEXT_SIZE=2048
CLILAMA_STREAM_OUTPUT=true
EOF

# Run with .env file
docker run --rm -it \
  -v clilama-models:/root/.clilama/models \
  --env-file .env \
  clilama:latest run tinylama "Hello!"
```

## GPU Support

### Requirements

1. **NVIDIA GPU** with CUDA support
2. **NVIDIA Drivers** installed on host
3. **nvidia-docker** or Docker with `--gpus` support

### Installation

**Ubuntu/Debian:**
```bash
# Install NVIDIA Container Toolkit
distribution=$(. /etc/os-release;echo $ID$VERSION_ID)
curl -s -L https://nvidia.github.io/nvidia-docker/gpgkey | sudo apt-key add -
curl -s -L https://nvidia.github.io/nvidia-docker/$distribution/nvidia-docker.list | \
  sudo tee /etc/apt/sources.list.d/nvidia-docker.list

sudo apt-get update
sudo apt-get install -y nvidia-docker2
sudo systemctl restart docker
```

**Test GPU:**
```bash
docker run --rm --gpus all nvidia/cuda:12.2.0-base-ubuntu22.04 nvidia-smi
```

### Building GPU Image

```bash
docker build -f Dockerfile.gpu -t clilama:gpu .
```

This can take 10-15 minutes as it compiles llama-cpp-python with CUDA support.

### Running with GPU

```bash
docker run --rm -it \
  --gpus all \
  -v clilama-models:/root/.clilama/models \
  clilama:gpu run tinylama "Hello!"
```

## Development Setup

### Mount Source Code

For development, mount your source code:

```bash
docker run --rm -it \
  -v $(pwd)/src:/app/src \
  -v clilama-models:/root/.clilama/models \
  clilama:latest run tinylama "Test changes"
```

### Interactive Container

```bash
# Start a shell in the container
docker run --rm -it \
  -v $(pwd)/src:/app/src \
  -v clilama-models:/root/.clilama/models \
  --entrypoint /bin/bash \
  clilama:latest

# Inside container:
# clilama --help
# python -m clilama run tinylama "Hello"
```

## Troubleshooting

### "No such command 'run'"

The container may have cached an old version. Rebuild:

```bash
docker build --no-cache -t clilama:latest .
```

### Out of Memory

Reduce context size or use a smaller model:

```bash
docker run --rm -it \
  -v clilama-models:/root/.clilama/models \
  -e CLILAMA_DEFAULT_CONTEXT_SIZE=1024 \
  clilama:latest run tinylama "Hello"
```

### GPU Not Detected

Check NVIDIA drivers and Docker GPU support:

```bash
# Check host drivers
nvidia-smi

# Check Docker GPU access
docker run --rm --gpus all nvidia/cuda:12.2.0-base-ubuntu22.04 nvidia-smi
```

### Build Fails

For llama-cpp-python build issues:

```bash
# Build with more memory
docker build --memory=4g -t clilama:latest .

# Or build GPU version which has more explicit dependencies
docker build -f Dockerfile.gpu -t clilama:latest .
```

## Best Practices

1. **Use volumes** for model storage to persist across runs
2. **Tag your images** with versions: `docker build -t clilama:v0.1.0 .`
3. **Use docker-compose** for complex setups
4. **Enable GPU** if available for better performance
5. **Backup models** before major updates
6. **Clean up** unused images: `docker system prune`

## Common Workflows

### First-Time Setup

```bash
# Build image
docker build -t clilama:latest .

# Download a model
docker run --rm -it \
  -v clilama-models:/root/.clilama/models \
  clilama:latest models install \
  https://huggingface.co/TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF/resolve/main/tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf \
  --name tinylama

# Test it
docker run --rm -it \
  -v clilama-models:/root/.clilama/models \
  clilama:latest run tinylama "Hello!"
```

### Daily Usage

```bash
# Create an alias
alias clilama='docker run --rm -it -v clilama-models:/root/.clilama/models clilama:latest'

# Use it like normal
clilama models list
clilama run tinylama "What is Docker?"
clilama shell tinylama
```

### Production Deployment

```bash
# Use docker-compose for production
docker-compose -f docker-compose.yml up -d

# Or create a systemd service
# See systemd example in deployment docs
```

## Image Sizes

- **CPU version**: ~2-3 GB
- **GPU version**: ~8-10 GB (includes CUDA toolkit)

## Next Steps

- Set up GPU support for faster inference
- Create custom images with pre-downloaded models
- Integrate with orchestration tools (Kubernetes, Docker Swarm)
- Build multi-architecture images (AMD64, ARM64)

## Additional Resources

- [Docker Documentation](https://docs.docker.com/)
- [NVIDIA Container Toolkit](https://github.com/NVIDIA/nvidia-docker)
- [llama.cpp Docker Guide](https://github.com/ggerganov/llama.cpp/blob/master/docs/docker.md)
