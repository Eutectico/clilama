# 🌐 API Providers Guide

clilama supports multiple LLM providers, both local and cloud-based APIs. This guide explains how to use different providers.

## Overview

clilama is a **universal LLM CLI** that works with:

- **Local Models** - GGUF models via llama.cpp (offline, free, private)
- **Anthropic Claude** - Claude 3.5 Sonnet and other Claude models
- **OpenAI** - GPT-4, GPT-3.5 and other OpenAI models
- **Google Gemini** - Gemini 1.5 Pro and other Gemini models

## Quick Start

### List Available Providers

```bash
clilama providers
```

This shows which providers are configured and available.

### Using Different Providers

```bash
# Local model (default)
clilama run tinylama "Hello!"

# Claude (Anthropic)
clilama run claude "Hello!" --provider anthropic

# GPT-4 (OpenAI)
clilama run gpt4 "Hello!" --provider openai

# Gemini (Google)
clilama run gemini "Hello!" --provider google
```

## Configuration

### 1. Get API Keys

**Anthropic Claude:**
- Visit: https://console.anthropic.com/
- Sign up and generate an API key
- Starts with: `sk-ant-...`

**OpenAI:**
- Visit: https://platform.openai.com/api-keys
- Create an API key
- Starts with: `sk-proj-...` or `sk-...`

**Google Gemini:**
- Visit: https://makersuite.google.com/app/apikey
- Create an API key

### 2. Set API Keys

**Option 1: .env File (Recommended)**

```bash
# Copy the example file
cp .env.example .env

# Edit and add your keys
nano .env
```

```bash
# Anthropic Claude
CLILAMA_ANTHROPIC_API_KEY=sk-ant-your-key-here
CLILAMA_ANTHROPIC_MODEL=claude-3-5-sonnet-20241022

# OpenAI
CLILAMA_OPENAI_API_KEY=sk-proj-your-key-here
CLILAMA_OPENAI_MODEL=gpt-4-turbo-preview

# Google Gemini
CLILAMA_GOOGLE_API_KEY=your-key-here
CLILAMA_GOOGLE_MODEL=gemini-1.5-pro-latest
```

**Option 2: Environment Variables**

```bash
export CLILAMA_ANTHROPIC_API_KEY="sk-ant-..."
export CLILAMA_OPENAI_API_KEY="sk-proj-..."
export CLILAMA_GOOGLE_API_KEY="..."
```

**Option 3: Command Line (for testing)**

```bash
CLILAMA_ANTHROPIC_API_KEY=sk-ant-... clilama run claude "Hello!" --provider anthropic
```

## Usage Examples

### Basic Usage

```bash
# Local model
clilama run tinylama "Explain quantum computing"

# Claude
clilama run claude "Explain quantum computing" --provider anthropic

# GPT-4
clilama run gpt4 "Explain quantum computing" --provider openai

# Gemini
clilama run gemini "Explain quantum computing" --provider google
```

### Interactive Shell

```bash
# Start a conversation with Claude
clilama shell claude --provider anthropic

# Start a conversation with GPT-4
clilama shell gpt4 --provider openai

# Start a conversation with Gemini
clilama shell gemini --provider google
```

### With Parameters

```bash
# Adjust temperature (creativity)
clilama run claude "Write a story" --provider anthropic --temperature 0.9

# Limit output tokens
clilama run gpt4 "Summarize AI" --provider openai --max-tokens 100

# No streaming (wait for complete response)
clilama run gemini "Quick answer" --provider google --no-stream
```

### Piping Input

```bash
# Send file content to Claude
cat document.txt | clilama run claude --provider anthropic

# Chain commands
echo "Translate to French: Hello world" | clilama run gpt4 --provider openai
```

## Provider Comparison

| Provider | Best For | Speed | Cost | Privacy |
|----------|----------|-------|------|---------|
| **Local** | Privacy, offline use | Medium-Fast | Free | 100% Private |
| **Anthropic** | Long context, accuracy | Fast | Medium | API-based |
| **OpenAI** | Wide model selection | Fast | Low-High | API-based |
| **Google** | Integration, free tier | Fast | Low | API-based |

## Available Models

### Local Models

Any GGUF model you install:

```bash
clilama models list
clilama run <model-name> "prompt"
```

### Anthropic Claude Models

Configure via `CLILAMA_ANTHROPIC_MODEL`:

- `claude-3-5-sonnet-20241022` - Latest, most capable (default)
- `claude-3-opus-20240229` - Most intelligent
- `claude-3-sonnet-20240229` - Balanced
- `claude-3-haiku-20240307` - Fastest, cheapest

### OpenAI Models

Configure via `CLILAMA_OPENAI_MODEL`:

- `gpt-4-turbo-preview` - Latest GPT-4 (default)
- `gpt-4` - Standard GPT-4
- `gpt-3.5-turbo` - Fast and economical
- `gpt-4o` - Optimized version

### Google Gemini Models

Configure via `CLILAMA_GOOGLE_MODEL`:

- `gemini-1.5-pro-latest` - Most capable (default)
- `gemini-1.5-flash-latest` - Faster, cheaper
- `gemini-pro` - Standard version

## Advanced Configuration

### Custom Model Selection

```bash
# In .env file
CLILAMA_ANTHROPIC_MODEL=claude-3-opus-20240229
CLILAMA_OPENAI_MODEL=gpt-3.5-turbo
CLILAMA_GOOGLE_MODEL=gemini-1.5-flash-latest
```

### Default Provider

```bash
# Set default provider
CLILAMA_DEFAULT_PROVIDER=anthropic

# Now this uses Claude by default
clilama run claude "Hello!"
```

### Provider-Specific Settings

Each provider respects the standard settings:

```bash
CLILAMA_DEFAULT_TEMPERATURE=0.7
CLILAMA_DEFAULT_MAX_TOKENS=2048
```

## Docker Usage

### With API Keys

```bash
# Pass API keys to Docker
docker run --rm -it \
  -e CLILAMA_ANTHROPIC_API_KEY="$CLILAMA_ANTHROPIC_API_KEY" \
  -e CLILAMA_OPENAI_API_KEY="$CLILAMA_OPENAI_API_KEY" \
  -v clilama-models:/root/.clilama/models \
  clilama:latest run claude "Hello!" --provider anthropic

# Or use .env file
docker run --rm -it \
  --env-file .env \
  -v clilama-models:/root/.clilama/models \
  clilama:latest run claude "Hello!" --provider anthropic
```

### Docker Compose

```yaml
services:
  clilama:
    image: clilama:latest
    env_file: .env
    volumes:
      - clilama-models:/root/.clilama/models
```

## Troubleshooting

### "API key not found"

```bash
# Check if API key is set
clilama providers

# Verify environment variable
echo $CLILAMA_ANTHROPIC_API_KEY

# Check .env file
cat .env | grep ANTHROPIC_API_KEY
```

### Authentication Errors

- **Anthropic**: Verify key starts with `sk-ant-`
- **OpenAI**: Verify key starts with `sk-` and is valid
- **Google**: Ensure API is enabled in Google Cloud Console

### Rate Limiting

API providers have rate limits. If you hit them:

1. Wait a few seconds and retry
2. Use a local model for high-volume tasks
3. Implement retry logic in scripts

### Network Issues

API providers require internet connection:

```bash
# Test connectivity
curl -I https://api.anthropic.com
curl -I https://api.openai.com
curl -I https://generativelanguage.googleapis.com
```

## Cost Considerations

### Pricing (Approximate)

**Anthropic Claude 3.5 Sonnet:**
- Input: $3 per million tokens
- Output: $15 per million tokens

**OpenAI GPT-4 Turbo:**
- Input: $10 per million tokens
- Output: $30 per million tokens

**Google Gemini Pro:**
- Free tier available
- Paid: $0.5 per million tokens

### Cost Optimization

1. **Use local models** for development and testing
2. **Use cheaper models** for simple tasks (Claude Haiku, GPT-3.5)
3. **Limit max_tokens** to avoid unexpected costs
4. **Monitor usage** via provider dashboards

## Security Best Practices

1. **Never commit API keys** to git (use .env, add to .gitignore)
2. **Use environment variables** in production
3. **Rotate keys** regularly
4. **Use separate keys** for dev/prod
5. **Monitor API usage** for unexpected activity

## Switching Between Providers

### Compare Responses

```bash
# Compare same prompt across providers
echo "Explain neural networks" | tee \
  >(clilama run tinylama > local.txt) \
  >(clilama run claude --provider anthropic > claude.txt) \
  >(clilama run gpt4 --provider openai > gpt4.txt) \
  >(clilama run gemini --provider google > gemini.txt)
```

### Smart Routing

Use different providers for different tasks:

```bash
# Use local for quick tasks
clilama run tinylama "Quick summary"

# Use Claude for long context
cat large_document.txt | clilama run claude --provider anthropic

# Use GPT-4 for code generation
clilama run gpt4 "Write a Python function" --provider openai

# Use Gemini for multimodal (future)
clilama run gemini "Analyze image" --provider google
```

## Integration Examples

### Shell Scripts

```bash
#!/bin/bash
# smart-llm.sh - Choose provider based on task

if [ -f ".env" ]; then
    task="$1"

    case "$task" in
        code)
            clilama run gpt4 "${@:2}" --provider openai
            ;;
        research)
            clilama run claude "${@:2}" --provider anthropic
            ;;
        quick)
            clilama run tinylama "${@:2}"
            ;;
        *)
            echo "Usage: $0 {code|research|quick} <prompt>"
            ;;
    esac
fi
```

### Python Integration

```python
import subprocess
import os

def ask_llm(prompt, provider="local", model="tinylama"):
    """Ask an LLM via clilama."""
    cmd = ["clilama", "run", model, prompt]

    if provider != "local":
        cmd.extend(["--provider", provider])

    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        check=True
    )

    return result.stdout

# Usage
response = ask_llm("Hello!", provider="anthropic", model="claude")
print(response)
```

## Next Steps

- Try all providers to find your favorite
- Set up API keys for backup options
- Use local models for privacy-sensitive tasks
- Monitor costs with API provider dashboards
- Explore advanced features (streaming, temperature, etc.)

## Support

For provider-specific issues:
- **Anthropic**: https://support.anthropic.com
- **OpenAI**: https://help.openai.com
- **Google**: https://developers.googleblog.com/

For clilama issues:
- GitHub Issues: https://github.com/yourusername/clilama/issues
