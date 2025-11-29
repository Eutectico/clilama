"""Application settings and configuration."""

from pathlib import Path
from typing import Optional
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Global application settings."""

    model_config = SettingsConfigDict(
        env_prefix="CLILAMA_",
        env_file=".env",
        env_file_encoding="utf-8",
    )

    # Model settings
    models_dir: Path = Path.home() / ".clilama" / "models"
    default_model: Optional[str] = None
    default_provider: str = "local"  # local, anthropic, openai, google

    # Generation defaults
    default_temperature: float = 0.7
    default_top_p: float = 0.95
    default_context_size: int = 2048
    default_max_tokens: Optional[int] = None

    # CLI settings
    stream_output: bool = True
    color_output: bool = True

    # API Keys for remote providers
    anthropic_api_key: Optional[str] = None
    openai_api_key: Optional[str] = None
    google_api_key: Optional[str] = None

    # Provider-specific model defaults
    anthropic_model: str = "claude-3-5-sonnet-20241022"
    openai_model: str = "gpt-4-turbo-preview"
    google_model: str = "gemini-1.5-pro-latest"


_settings: Optional[Settings] = None


def get_settings() -> Settings:
    """Get or create the global settings instance."""
    global _settings
    if _settings is None:
        _settings = Settings()
    return _settings
