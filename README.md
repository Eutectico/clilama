# 🦙 clilama — Universal CLI for LLMs

*A fast, flexible, and developer-friendly command-line interface for Large Language Models - both local and cloud-based.*

## 🚀 Overview

**clilama** is a universal CLI for Large Language Models that works with **both local models and cloud APIs**. It provides a unified interface for Claude, GPT-4, Gemini, and local GGUF models - all from your terminal.

One command-line tool for all your LLM needs:
- 🏠 **Local Models** - Run GGUF models offline (llama.cpp)
- ☁️ **Anthropic Claude** - Claude 3.5 Sonnet and other Claude models
- 🤖 **OpenAI** - GPT-4, GPT-3.5, and other OpenAI models
- 🌟 **Google Gemini** - Gemini 1.5 Pro and other Gemini models

Whether you're building automation scripts, experimenting with models, or integrating LLMs into your workflow — **clilama** provides a simple, consistent interface across all providers.

## ✨ Features

* 🌐 **Multi-Provider Support** - Local models, Claude, GPT-4, Gemini from one CLI
* 💬 **Interactive shell mode** for conversational sessions
* ⚡ **Streamed output** for real-time token generation
* 📦 **Model management** (install, list, remove local models)
* 🔧 **UNIX integration** - Piping, scripting, automation
* 🔒 **Privacy-first** - Run models locally or choose cloud APIs
* 🐳 **Docker support** - CPU and GPU-optimized containers
* 🎨 **Beautiful output** - Rich terminal UI with colors

## 🛠 Supported Providers

### Local
* **llama.cpp** - GGUF models (TinyLlama, Llama, Mistral, etc.)

### Cloud APIs
* **Anthropic Claude** - Claude 3.5 Sonnet, Opus, Haiku
* **OpenAI** - GPT-4 Turbo, GPT-4, GPT-3.5
* **Google Gemini** - Gemini 1.5 Pro, Flash

### Extensible
* Plugin system for custom backends

## 📦 Installation

### Option 1: Docker (Recommended)

```bash
# Clone the repository
git clone https://github.com/yourusername/clilama.git
cd clilama

# Build and run with Docker
docker build -t clilama:latest .

# Use the helper script
chmod +x docker-run.sh
./docker-run.sh models list
./docker-run.sh run tinylama "Hello!"
```

See [DOCKER.md](DOCKER.md) for complete Docker documentation.

### Option 2: Local Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/clilama.git
cd clilama

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode
pip install -e ".[dev]"
```

**📖 New to clilama? See the [Quick Start Guide](QUICKSTART_EN.md) for a complete walkthrough!**

## 💬 Usage

### List Available Providers

```bash
clilama providers
```

### Run with Different Providers

```bash
# Local model
clilama run tinylama "Write a haiku about Python"

# Claude (Anthropic)
clilama run claude "Write a haiku about Python" --provider anthropic

# GPT-4 (OpenAI)
clilama run gpt4 "Write a haiku about Python" --provider openai

# Gemini (Google)
clilama run gemini "Write a haiku about Python" --provider google
```

### Interactive Shell Mode

```bash
# Local
clilama shell tinylama

# Cloud APIs
clilama shell claude --provider anthropic
clilama shell gpt4 --provider openai
```

### Piping & UNIX Integration

```bash
# Pipe to any provider
echo "Summarize: ..." | clilama run claude --provider anthropic

cat document.txt | clilama run gpt4 --provider openai
```

### Manage Models

```bash
# List installed models
clilama models list

# Install a model from URL
clilama models install https://example.com/model.gguf --name llama3

# Install from local file
clilama models install /path/to/model.gguf --name mymodel

# Remove a model
clilama models remove llama3
```

### Quick Start: Download a Test Model

Use the included helper script to download a lightweight model:

```bash
# Download TinyLlama (recommended for testing)
python download_test_model.py
# Choose 'tinylama' when prompted

# Or download directly using clilama
clilama models install \
  https://huggingface.co/TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF/resolve/main/tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf \
  --name tinylama

# Test it
clilama run tinylama "Write a haiku about Python"
```

**Recommended Test Models:**
- **TinyLlama 1.1B** (~600 MB) - Fastest, best for development
- **Qwen 0.5B** (~350 MB) - Smallest option
- **Phi-2 2.7B** (~1.6 GB) - Better quality, still lightweight

For more models and detailed instructions, see [QUICKSTART_EN.md](QUICKSTART_EN.md).

## ⚙️ Configuration

### API Keys (for Cloud Providers)

To use cloud APIs, set your API keys in `.env` file:

```bash
# Copy example file
cp .env.example .env

# Edit and add your API keys
CLILAMA_ANTHROPIC_API_KEY=sk-ant-...
CLILAMA_OPENAI_API_KEY=sk-proj-...
CLILAMA_GOOGLE_API_KEY=...
```

Get your API keys:
- **Anthropic**: https://console.anthropic.com/
- **OpenAI**: https://platform.openai.com/api-keys
- **Google**: https://makersuite.google.com/app/apikey

### Other Settings

```bash
# Local models directory
CLILAMA_MODELS_DIR=~/.clilama/models

# Default settings
CLILAMA_DEFAULT_TEMPERATURE=0.7
CLILAMA_DEFAULT_CONTEXT_SIZE=2048

# Provider-specific models
CLILAMA_ANTHROPIC_MODEL=claude-3-5-sonnet-20241022
CLILAMA_OPENAI_MODEL=gpt-4-turbo-preview
CLILAMA_GOOGLE_MODEL=gemini-1.5-pro-latest
```

See `.env.example` for all available options and [API_PROVIDERS.md](API_PROVIDERS.md) for detailed configuration.

## 🏗 Architecture

Built with Python 3.9+ using modern best practices:

- **CLI Framework**: Typer with Rich for beautiful output
- **LLM Backend**: llama-cpp-python for local inference
- **Configuration**: Pydantic Settings
- **Extensible**: Plugin system for custom backends
- **Containerized**: Docker support for easy deployment

See [CLAUDE.md](CLAUDE.md) for detailed architecture documentation.

## 🐳 Docker Support

clilama includes full Docker support with:
- CPU-optimized containers
- GPU-accelerated containers (NVIDIA CUDA)
- Docker Compose configurations
- Persistent model storage via volumes

See [DOCKER.md](DOCKER.md) for complete documentation.

## 🧪 Development

```bash
# Run tests
pytest

# Format code
black src/ tests/

# Lint
ruff check src/ tests/

# Type checking
mypy src/
```

## 🤝 Contributing

Contributions are welcome!
Feel free to open issues, submit pull requests, or suggest new features.

## 📄 License

MIT License — see `LICENSE` for details.
