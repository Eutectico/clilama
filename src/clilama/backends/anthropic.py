"""Anthropic Claude backend implementation."""

from typing import Iterator, Optional
import httpx
from pydantic import BaseModel

from clilama.backends.base import Backend, BackendConfig


class AnthropicConfig(BaseModel):
    """Configuration for Anthropic Claude API."""

    api_key: str
    model: str = "claude-3-5-sonnet-20241022"
    max_tokens: int = 4096
    temperature: float = 0.7


class AnthropicBackend(Backend):
    """Backend implementation for Anthropic Claude API."""

    def __init__(self, config: BackendConfig, api_config: AnthropicConfig):
        super().__init__(config)
        self.api_config = api_config
        self.client: Optional[httpx.Client] = None
        self.base_url = "https://api.anthropic.com/v1"

    def load(self) -> None:
        """Initialize the API client."""
        self.client = httpx.Client(
            headers={
                "x-api-key": self.api_config.api_key,
                "anthropic-version": "2023-06-01",
                "content-type": "application/json",
            },
            timeout=60.0,
        )

    def generate(self, prompt: str, stream: bool = True) -> Iterator[str] | str:
        """Generate text using Claude API."""
        if self.client is None:
            raise RuntimeError("Backend not loaded. Call load() first.")

        payload = {
            "model": self.api_config.model,
            "max_tokens": self.api_config.max_tokens,
            "temperature": self.api_config.temperature,
            "messages": [{"role": "user", "content": prompt}],
            "stream": stream,
        }

        if stream:
            return self._generate_stream(payload)
        else:
            return self._generate_complete(payload)

    def _generate_stream(self, payload: dict) -> Iterator[str]:
        """Stream tokens from Claude API."""
        with self.client.stream("POST", f"{self.base_url}/messages", json=payload) as response:
            response.raise_for_status()

            for line in response.iter_lines():
                if not line.strip():
                    continue

                if line.startswith("data: "):
                    data = line[6:]  # Remove "data: " prefix

                    if data == "[DONE]":
                        break

                    try:
                        import json

                        event = json.loads(data)

                        # Handle different event types
                        if event.get("type") == "content_block_delta":
                            delta = event.get("delta", {})
                            if delta.get("type") == "text_delta":
                                yield delta.get("text", "")

                    except json.JSONDecodeError:
                        continue

    def _generate_complete(self, payload: dict) -> str:
        """Generate complete response from Claude API."""
        payload["stream"] = False
        response = self.client.post(f"{self.base_url}/messages", json=payload)
        response.raise_for_status()

        data = response.json()
        content = data.get("content", [])

        # Extract text from content blocks
        text_parts = [block["text"] for block in content if block.get("type") == "text"]
        return "".join(text_parts)

    def unload(self) -> None:
        """Close the API client."""
        if self.client is not None:
            self.client.close()
            self.client = None
