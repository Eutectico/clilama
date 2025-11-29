# 🚀 Quick Start Guide

## Installation & Setup

```bash
# 1. Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -e ".[dev]"
```

## Download Your First Test Model

### Option 1: Using the Helper Script (Easiest)

```bash
python download_test_model.py
```

Then choose:
- `tinylama` - Recommended for first tests (600 MB)
- `qwen-0.5b` - Smallest model (350 MB)
- `phi2` - Better quality (1.6 GB)
- `all` - Download all

### Option 2: Direct Download from HuggingFace

**TinyLlama (Recommended):**
```bash
clilama models install \
  https://huggingface.co/TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF/resolve/main/tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf \
  --name tinylama
```

**Qwen 0.5B (Smallest):**
```bash
clilama models install \
  https://huggingface.co/Qwen/Qwen2-0.5B-Instruct-GGUF/resolve/main/qwen2-0_5b-instruct-q4_k_m.gguf \
  --name qwen-0.5b
```

**Phi-2 (Better Quality):**
```bash
clilama models install \
  https://huggingface.co/TheBloke/phi-2-GGUF/resolve/main/phi-2.Q4_K_M.gguf \
  --name phi2
```

### Option 3: Manual Download

1. Go to HuggingFace: https://huggingface.co/TheBloke
2. Search for GGUF models (e.g., "TinyLlama GGUF")
3. Download a `.gguf` file (recommended: Q4_K_M quantization)
4. Install locally:

```bash
clilama models install /path/to/file.gguf --name my-model
```

## Usage

### List Installed Models

```bash
clilama models list
```

### Run a Single Prompt

```bash
clilama run tinylama "Write a haiku about Python"
```

### Interactive Chat Mode

```bash
clilama shell tinylama
```

In shell mode:
- Type your messages and press Enter
- Type `exit` or press Ctrl+D to quit

### Piping Input

```bash
echo "Summarize this text: ..." | clilama run tinylama
```

### Using Parameters

```bash
# Adjust temperature (0.0 = deterministic, 1.0 = creative)
clilama run tinylama "Tell me a story" --temperature 0.9

# Limit max tokens
clilama run tinylama "Explain AI" --max-tokens 100

# Disable streaming
clilama run tinylama "Hello" --no-stream
```

## Model Recommendations by Use Case

| Use Case | Model | Size | Reason |
|----------|-------|------|--------|
| Development/Testing | TinyLlama 1.1B | 600 MB | Fast, low RAM usage |
| Minimum Size | Qwen 0.5B | 350 MB | Smallest option |
| Better Quality | Phi-2 2.7B | 1.6 GB | Good balance |
| Production | Llama-3.2 3B | 2 GB | Modern architecture |

## Finding GGUF Models on HuggingFace

1. Visit https://huggingface.co/models
2. Search for: `GGUF <model-name>`
3. Popular sources:
   - **TheBloke** - Many quantized models
   - **Qwen** - Official Qwen models
   - **bartowski** - Newer quantizations
   - **QuantFactory** - Various models

4. Choose a quantization:
   - **Q4_K_M** - Recommended (good balance)
   - **Q5_K_M** - Better quality
   - **Q3_K_M** - Smaller, less quality
   - **Q8_0** - Best quality, largest file

5. Copy the download link:
   - Click on the `.gguf` file
   - Right-click "download" → Copy link
   - URL should end with: `.../resolve/main/model.gguf`

## Understanding GGUF Quantization

Quantization reduces model size by using fewer bits per parameter:

| Quantization | Quality | Size | Speed | Use Case |
|-------------|---------|------|-------|----------|
| Q2_K | Lowest | Smallest | Fastest | Experimentation only |
| Q3_K_M | Low | Small | Fast | Resource-constrained |
| Q4_K_M | Good | Medium | Good | **Recommended default** |
| Q5_K_M | Better | Larger | Slower | Better quality needed |
| Q6_K | High | Large | Slow | Near-original quality |
| Q8_0 | Highest | Largest | Slowest | Maximum quality |

**Recommendation**: Start with Q4_K_M for the best balance.

## Configuration

### Environment Variables

Create a `.env` file:

```bash
# Model storage location
CLILAMA_MODELS_DIR=~/.clilama/models

# Default model (optional)
CLILAMA_DEFAULT_MODEL=tinylama

# Generation defaults
CLILAMA_DEFAULT_TEMPERATURE=0.7
CLILAMA_DEFAULT_TOP_P=0.95
CLILAMA_DEFAULT_CONTEXT_SIZE=2048

# Output settings
CLILAMA_STREAM_OUTPUT=true
CLILAMA_COLOR_OUTPUT=true
```

### Model Storage

By default, models are stored in `~/.clilama/models/`

You can change this with:
- `CLILAMA_MODELS_DIR` environment variable
- `.env` file configuration

## Troubleshooting

### "Model not found"
```bash
# List installed models
clilama models list

# Check the models directory
ls ~/.clilama/models/
```

### "Module not found"
```bash
# Ensure virtual environment is activated
source venv/bin/activate

# Reinstall
pip install -e ".[dev]"
```

### llama-cpp-python Installation Fails

**Linux/Ubuntu:**
```bash
sudo apt-get update
sudo apt-get install build-essential python3-dev cmake

# Then retry
pip install llama-cpp-python
```

**macOS:**
```bash
brew install cmake

# Then retry
pip install llama-cpp-python
```

**Windows:**
- Install Visual Studio Build Tools
- Or use pre-built wheels: `pip install llama-cpp-python --prefer-binary`

### Out of Memory

If the model is too large:
1. Use a smaller model (Qwen 0.5B)
2. Use a lower quantization (Q4_K_M → Q3_K_M)
3. Reduce context size: `CLILAMA_DEFAULT_CONTEXT_SIZE=1024`

### Slow Generation

To improve speed:
1. Use a smaller model
2. Use lower quantization (Q4_K_M is good)
3. Ensure you're not running other heavy processes
4. Check if GPU acceleration is available (llama-cpp-python with CUDA/Metal)

## Advanced Usage

### Scripting with clilama

```bash
#!/bin/bash
# Generate commit messages from git diff
git diff | clilama run tinylama "Suggest a commit message for these changes:"
```

### Batch Processing

```bash
# Process multiple files
for file in *.txt; do
  cat "$file" | clilama run tinylama "Summarize this:" > "${file%.txt}_summary.txt"
done
```

### JSON Output (Future Feature)

```bash
# Coming soon: structured output
clilama run tinylama "Extract entities" --format json
```

## Model Management Commands

```bash
# List all installed models
clilama models list

# Install from URL
clilama models install <url> --name <model-name>

# Install from local file
clilama models install /path/to/model.gguf --name <model-name>

# Remove a model
clilama models remove <model-name>

# Remove with confirmation
clilama models remove <model-name> --force
```

## Performance Tips

1. **First Run**: Model loading takes time. Subsequent runs are faster.
2. **Context Size**: Larger context = more memory. Start with 2048.
3. **Streaming**: Enabled by default for better UX. Use `--no-stream` for complete output.
4. **Temperature**: Lower (0.1-0.3) for factual, higher (0.7-0.9) for creative tasks.

## Popular Model Collections

### For Development
- TinyLlama 1.1B
- Qwen2 0.5B
- Phi-2 2.7B

### For Production
- Llama 3.2 3B
- Qwen2.5 3B
- Phi-3.5 Mini

### For Quality
- Llama 3.1 8B
- Qwen2.5 7B
- Mistral 7B

## Next Steps

- Experiment with different models
- Try various temperature settings
- Integrate clilama into your scripts
- Build custom backends in `src/clilama/backends/`
- Add conversation history to shell mode
- Implement system prompts and templates

## Getting Help

- Check `CLAUDE.md` for architecture details
- Review `README.md` for project overview
- Visit issues: https://github.com/yourusername/clilama/issues

Happy hacking! 🦙
