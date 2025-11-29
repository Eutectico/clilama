# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**clilama** is a lightweight CLI tool for running, managing, and interacting with Large Language Models locally. The goal is to provide a fast, flexible, and developer-friendly command-line interface that makes LLMs simple, scriptable, and easy to integrate into any workflow.

## Technology Stack

- **Language**: Python 3.9+
- **CLI Framework**: Typer (with Rich for beautiful terminal output)
- **Primary Backend**: llama-cpp-python for local GGUF model inference
- **Configuration**: Pydantic Settings with .env support
- **Testing**: pytest with coverage
- **Code Quality**: Black, Ruff, mypy

## Architecture

### Directory Structure

```
clilama/
├── pyproject.toml          # Modern Python packaging with dependencies
├── src/clilama/            # Main application package
│   ├── cli/                # CLI commands (Typer-based)
│   │   ├── main.py         # App entry point, version, global options
│   │   ├── run.py          # 'run' command - single prompt execution
│   │   ├── shell.py        # 'shell' command - interactive mode
│   │   └── models.py       # 'models' subcommand - list/install/remove
│   ├── backends/           # LLM backend implementations
│   │   ├── base.py         # Abstract Backend class
│   │   ├── llamacpp.py     # llama.cpp implementation
│   │   └── api.py          # (Future) Remote API backends
│   ├── models/             # Model management
│   │   └── manager.py      # Download, install, list, remove models
│   ├── config/             # Configuration management
│   │   └── settings.py     # Pydantic Settings with env vars
│   └── utils/              # Utilities (streaming, piping, etc.)
├── tests/                  # Test suite
└── models/                 # Local model storage (gitignored)
```

### Key Design Patterns

**Backend Plugin System**: All LLM backends inherit from `backends.base.Backend` abstract class, which defines:
- `load()`: Load model into memory
- `generate(prompt, stream)`: Generate text (streaming or complete)
- `unload()`: Free model from memory
- Context manager support (`with backend: ...`)

**Model Management**: `ModelManager` handles:
- Installing models from URLs or local paths
- Listing installed models in `~/.clilama/models`
- Resolving model names to file paths
- Removing models

**Configuration**: `Settings` class (Pydantic) supports:
- Environment variables with `CLILAMA_` prefix
- `.env` file loading
- Type-safe configuration with defaults

## Development Commands

### Setup

**Local Development:**
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode with dev dependencies
pip install -e ".[dev]"

# Or use make
make dev
```

**Docker (Recommended for Production):**
```bash
# Build Docker image
make docker-build

# Or manually
docker build -t clilama:latest .

# Run commands
make docker-run ARGS="models list"
./docker-run.sh models list
```

### Running the CLI

```bash
# After installation
clilama --help
clilama run <model> "prompt"
clilama shell <model>
clilama models list
clilama models install <url-or-path>

# Or run directly from source
python -m clilama --help
```

### Testing

```bash
# Run all tests with coverage
pytest

# Run specific test file
pytest tests/test_backends/

# Run with verbose output
pytest -v
```

### Code Quality

```bash
# Format code
black src/ tests/
# Or: make format

# Lint code
ruff check src/ tests/
# Or: make lint

# Type checking
mypy src/
```

### Docker Commands

```bash
# Build images
make docker-build          # CPU version
make docker-build-gpu      # GPU version with CUDA

# Run commands
make docker-run ARGS="models list"
make docker-run ARGS="run tinylama 'Hello'"

# Install test model
make docker-install-tinylama

# Run full test
make docker-test

# Clean up
make docker-clean
```

See [DOCKER.md](DOCKER.md) for comprehensive Docker documentation.

## Key Implementation Details

### Backend Context Manager Pattern

Backends support context managers for automatic loading/unloading:

```python
with LlamaCppBackend(config) as backend:
    for token in backend.generate(prompt, stream=True):
        print(token, end="")
```

### Streaming vs Complete Generation

The `generate()` method returns different types based on the `stream` parameter:
- `stream=True`: Returns `Iterator[str]` yielding tokens
- `stream=False`: Returns complete `str` response

### UNIX Piping Support

The `run` command checks `sys.stdin.isatty()` to detect piped input:

```bash
echo "Summarize this" | clilama run model_name
```

### Model Storage

Models are stored in `~/.clilama/models/` by default, configurable via:
- `CLILAMA_MODELS_DIR` environment variable
- `.env` file
- Command-line configuration (future enhancement)

## Environment Configuration

Copy `.env.example` to `.env` and customize:

```bash
CLILAMA_MODELS_DIR=~/.clilama/models
CLILAMA_DEFAULT_MODEL=llama3
CLILAMA_DEFAULT_TEMPERATURE=0.7
CLILAMA_DEFAULT_CONTEXT_SIZE=2048
```

## Adding New Backends

1. Create a new file in `src/clilama/backends/`
2. Inherit from `Backend` base class
3. Implement `load()`, `generate()`, and `unload()` methods
4. Add any backend-specific configuration to `BackendConfig`

Example structure in `backends/api.py`:

```python
class APIBackend(Backend):
    def load(self) -> None:
        # Initialize API client
        pass

    def generate(self, prompt: str, stream: bool = True) -> Iterator[str] | str:
        # Call remote API
        pass

    def unload(self) -> None:
        # Cleanup connections
        pass
```
