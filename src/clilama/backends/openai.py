"""OpenAI backend implementation."""

from typing import Iterator, Optional
import httpx
from pydantic import BaseModel

from clilama.backends.base import Backend, BackendConfig


class OpenAIConfig(BaseModel):
    """Configuration for OpenAI API."""

    api_key: str
    model: str = "gpt-4-turbo-preview"
    max_tokens: Optional[int] = None
    temperature: float = 0.7
    base_url: str = "https://api.openai.com/v1"


class OpenAIBackend(Backend):
    """Backend implementation for OpenAI API."""

    def __init__(self, config: BackendConfig, api_config: OpenAIConfig):
        super().__init__(config)
        self.api_config = api_config
        self.client: Optional[httpx.Client] = None

    def load(self) -> None:
        """Initialize the API client."""
        self.client = httpx.Client(
            headers={
                "Authorization": f"Bearer {self.api_config.api_key}",
                "Content-Type": "application/json",
            },
            timeout=60.0,
        )

    def generate(self, prompt: str, stream: bool = True) -> Iterator[str] | str:
        """Generate text using OpenAI API."""
        if self.client is None:
            raise RuntimeError("Backend not loaded. Call load() first.")

        payload = {
            "model": self.api_config.model,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": self.api_config.temperature,
            "stream": stream,
        }

        if self.api_config.max_tokens:
            payload["max_tokens"] = self.api_config.max_tokens

        if stream:
            return self._generate_stream(payload)
        else:
            return self._generate_complete(payload)

    def _generate_stream(self, payload: dict) -> Iterator[str]:
        """Stream tokens from OpenAI API."""
        with self.client.stream(
            "POST", f"{self.api_config.base_url}/chat/completions", json=payload
        ) as response:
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
                        choices = event.get("choices", [])

                        if choices:
                            delta = choices[0].get("delta", {})
                            content = delta.get("content", "")
                            if content:
                                yield content

                    except json.JSONDecodeError:
                        continue

    def _generate_complete(self, payload: dict) -> str:
        """Generate complete response from OpenAI API."""
        payload["stream"] = False
        response = self.client.post(f"{self.api_config.base_url}/chat/completions", json=payload)
        response.raise_for_status()

        data = response.json()
        choices = data.get("choices", [])

        if choices:
            message = choices[0].get("message", {})
            return message.get("content", "")

        return ""

    def unload(self) -> None:
        """Close the API client."""
        if self.client is not None:
            self.client.close()
            self.client = None
