"""Google Gemini backend implementation."""

from typing import Iterator, Optional
import httpx
from pydantic import BaseModel

from clilama.backends.base import Backend, BackendConfig


class GoogleConfig(BaseModel):
    """Configuration for Google Gemini API."""

    api_key: str
    model: str = "gemini-1.5-pro-latest"
    temperature: float = 0.7
    max_tokens: Optional[int] = None


class GoogleBackend(Backend):
    """Backend implementation for Google Gemini API."""

    def __init__(self, config: BackendConfig, api_config: GoogleConfig):
        super().__init__(config)
        self.api_config = api_config
        self.client: Optional[httpx.Client] = None
        self.base_url = "https://generativelanguage.googleapis.com/v1beta"

    def load(self) -> None:
        """Initialize the API client."""
        self.client = httpx.Client(timeout=60.0)

    def generate(self, prompt: str, stream: bool = True) -> Iterator[str] | str:
        """Generate text using Gemini API."""
        if self.client is None:
            raise RuntimeError("Backend not loaded. Call load() first.")

        # Gemini uses a different API structure
        generation_config = {
            "temperature": self.api_config.temperature,
        }

        if self.api_config.max_tokens:
            generation_config["maxOutputTokens"] = self.api_config.max_tokens

        payload = {
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": generation_config,
        }

        if stream:
            return self._generate_stream(payload)
        else:
            return self._generate_complete(payload)

    def _generate_stream(self, payload: dict) -> Iterator[str]:
        """Stream tokens from Gemini API."""
        url = (
            f"{self.base_url}/models/{self.api_config.model}:streamGenerateContent"
            f"?key={self.api_config.api_key}"
        )

        with self.client.stream("POST", url, json=payload) as response:
            response.raise_for_status()

            for line in response.iter_lines():
                if not line.strip():
                    continue

                try:
                    import json

                    # Gemini returns JSON objects, not SSE format
                    data = json.loads(line)

                    candidates = data.get("candidates", [])
                    if candidates:
                        content = candidates[0].get("content", {})
                        parts = content.get("parts", [])
                        for part in parts:
                            text = part.get("text", "")
                            if text:
                                yield text

                except json.JSONDecodeError:
                    continue

    def _generate_complete(self, payload: dict) -> str:
        """Generate complete response from Gemini API."""
        url = (
            f"{self.base_url}/models/{self.api_config.model}:generateContent"
            f"?key={self.api_config.api_key}"
        )

        response = self.client.post(url, json=payload)
        response.raise_for_status()

        data = response.json()
        candidates = data.get("candidates", [])

        if candidates:
            content = candidates[0].get("content", {})
            parts = content.get("parts", [])
            text_parts = [part.get("text", "") for part in parts]
            return "".join(text_parts)

        return ""

    def unload(self) -> None:
        """Close the API client."""
        if self.client is not None:
            self.client.close()
            self.client = None
