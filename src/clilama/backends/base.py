"""Base backend interface for LLM implementations."""

from abc import ABC, abstractmethod
from typing import Iterator, Optional
from pydantic import BaseModel


class BackendConfig(BaseModel):
    """Configuration for a backend."""

    model_path: str
    context_size: int = 2048
    temperature: float = 0.7
    top_p: float = 0.95
    max_tokens: Optional[int] = None
    stop_sequences: list[str] = []


class Backend(ABC):
    """Abstract base class for LLM backends."""

    def __init__(self, config: BackendConfig):
        self.config = config

    @abstractmethod
    def load(self) -> None:
        """Load the model into memory."""
        pass

    @abstractmethod
    def generate(self, prompt: str, stream: bool = True) -> Iterator[str] | str:
        """
        Generate a response from the model.

        Args:
            prompt: Input text to generate from
            stream: If True, yield tokens as they're generated. If False, return complete response.

        Returns:
            Iterator of tokens if stream=True, complete string if stream=False
        """
        pass

    @abstractmethod
    def unload(self) -> None:
        """Unload the model from memory."""
        pass

    def __enter__(self) -> "Backend":
        """Context manager entry."""
        self.load()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        """Context manager exit."""
        self.unload()
