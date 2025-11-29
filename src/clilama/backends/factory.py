"""Backend factory for creating the appropriate backend based on provider."""

from typing import Optional
from pathlib import Path

from clilama.backends.base import Backend, BackendConfig
from clilama.backends.llamacpp import LlamaCppBackend
from clilama.backends.anthropic import AnthropicBackend, AnthropicConfig
from clilama.backends.openai import OpenAIBackend, OpenAIConfig
from clilama.backends.google import GoogleBackend, GoogleConfig
from clilama.config import get_settings
from clilama.models import ModelManager


class BackendFactory:
    """Factory for creating backend instances."""

    @staticmethod
    def create_backend(
        model_or_provider: str,
        provider: Optional[str] = None,
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None,
    ) -> Backend:
        """
        Create a backend instance based on the provider.

        Args:
            model_or_provider: Model name (for local) or provider name (anthropic/openai/google)
            provider: Explicit provider override (local/anthropic/openai/google)
            temperature: Temperature override
            max_tokens: Max tokens override

        Returns:
            Backend instance

        Examples:
            # Local model
            create_backend("tinylama")
            create_backend("tinylama", provider="local")

            # Remote APIs
            create_backend("claude", provider="anthropic")
            create_backend("gpt4", provider="openai")
            create_backend("gemini", provider="google")
        """
        settings = get_settings()

        # Determine the provider
        if provider is None:
            # Auto-detect from model_or_provider
            if model_or_provider in ["claude", "anthropic"]:
                provider = "anthropic"
            elif model_or_provider in ["gpt", "gpt4", "openai"]:
                provider = "openai"
            elif model_or_provider in ["gemini", "google"]:
                provider = "google"
            else:
                # Default to local
                provider = "local"

        # Get temperature and max_tokens
        temp = temperature if temperature is not None else settings.default_temperature
        tokens = max_tokens if max_tokens is not None else settings.default_max_tokens

        # Create backend based on provider
        if provider == "anthropic":
            return BackendFactory._create_anthropic_backend(temp, tokens)

        elif provider == "openai":
            return BackendFactory._create_openai_backend(temp, tokens)

        elif provider == "google":
            return BackendFactory._create_google_backend(temp, tokens)

        elif provider == "local":
            return BackendFactory._create_local_backend(
                model_or_provider, temp, tokens, settings
            )

        else:
            raise ValueError(f"Unknown provider: {provider}")

    @staticmethod
    def _create_local_backend(
        model_name: str,
        temperature: float,
        max_tokens: Optional[int],
        settings,
    ) -> LlamaCppBackend:
        """Create a local llama.cpp backend."""
        model_manager = ModelManager(settings.models_dir)
        model_path = model_manager.get_model_path(model_name)

        if model_path is None:
            raise ValueError(
                f"Model '{model_name}' not found. "
                f"Install it with: clilama models install <url> --name {model_name}"
            )

        config = BackendConfig(
            model_path=str(model_path),
            context_size=settings.default_context_size,
            temperature=temperature,
            top_p=settings.default_top_p,
            max_tokens=max_tokens,
        )

        return LlamaCppBackend(config)

    @staticmethod
    def _create_anthropic_backend(
        temperature: float,
        max_tokens: Optional[int],
    ) -> AnthropicBackend:
        """Create an Anthropic Claude backend."""
        settings = get_settings()

        if not settings.anthropic_api_key:
            raise ValueError(
                "Anthropic API key not found. "
                "Set CLILAMA_ANTHROPIC_API_KEY environment variable or add to .env file"
            )

        config = BackendConfig(
            model_path="",  # Not used for API backends
            temperature=temperature,
            max_tokens=max_tokens or 4096,
        )

        api_config = AnthropicConfig(
            api_key=settings.anthropic_api_key,
            model=settings.anthropic_model,
            temperature=temperature,
            max_tokens=max_tokens or 4096,
        )

        return AnthropicBackend(config, api_config)

    @staticmethod
    def _create_openai_backend(
        temperature: float,
        max_tokens: Optional[int],
    ) -> OpenAIBackend:
        """Create an OpenAI backend."""
        settings = get_settings()

        if not settings.openai_api_key:
            raise ValueError(
                "OpenAI API key not found. "
                "Set CLILAMA_OPENAI_API_KEY environment variable or add to .env file"
            )

        config = BackendConfig(
            model_path="",  # Not used for API backends
            temperature=temperature,
            max_tokens=max_tokens,
        )

        api_config = OpenAIConfig(
            api_key=settings.openai_api_key,
            model=settings.openai_model,
            temperature=temperature,
            max_tokens=max_tokens,
        )

        return OpenAIBackend(config, api_config)

    @staticmethod
    def _create_google_backend(
        temperature: float,
        max_tokens: Optional[int],
    ) -> GoogleBackend:
        """Create a Google Gemini backend."""
        settings = get_settings()

        if not settings.google_api_key:
            raise ValueError(
                "Google API key not found. "
                "Set CLILAMA_GOOGLE_API_KEY environment variable or add to .env file"
            )

        config = BackendConfig(
            model_path="",  # Not used for API backends
            temperature=temperature,
            max_tokens=max_tokens,
        )

        api_config = GoogleConfig(
            api_key=settings.google_api_key,
            model=settings.google_model,
            temperature=temperature,
            max_tokens=max_tokens,
        )

        return GoogleBackend(config, api_config)


def list_available_providers() -> dict[str, dict]:
    """List all available providers and their status."""
    settings = get_settings()
    model_manager = ModelManager(settings.models_dir)

    return {
        "local": {
            "available": True,
            "models": model_manager.list_models(),
            "description": "Local GGUF models via llama.cpp",
        },
        "anthropic": {
            "available": bool(settings.anthropic_api_key),
            "model": settings.anthropic_model,
            "description": "Anthropic Claude API",
            "requires": "CLILAMA_ANTHROPIC_API_KEY",
        },
        "openai": {
            "available": bool(settings.openai_api_key),
            "model": settings.openai_model,
            "description": "OpenAI GPT API",
            "requires": "CLILAMA_OPENAI_API_KEY",
        },
        "google": {
            "available": bool(settings.google_api_key),
            "model": settings.google_model,
            "description": "Google Gemini API",
            "requires": "CLILAMA_GOOGLE_API_KEY",
        },
    }
