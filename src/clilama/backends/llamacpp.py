"""llama.cpp backend implementation."""

from typing import Iterator, Optional
from llama_cpp import Llama

from clilama.backends.base import Backend, BackendConfig


class LlamaCppBackend(Backend):
    """Backend implementation using llama-cpp-python."""

    def __init__(self, config: BackendConfig):
        super().__init__(config)
        self._llm: Optional[Llama] = None

    def load(self) -> None:
        """Load the GGUF model using llama.cpp."""
        self._llm = Llama(
            model_path=self.config.model_path,
            n_ctx=self.config.context_size,
            verbose=False,
        )

    def generate(self, prompt: str, stream: bool = True) -> Iterator[str] | str:
        """Generate text using llama.cpp."""
        if self._llm is None:
            raise RuntimeError("Model not loaded. Call load() first or use context manager.")

        if stream:
            return self._generate_stream(prompt)
        else:
            return self._generate_complete(prompt)

    def _generate_stream(self, prompt: str) -> Iterator[str]:
        """Generate tokens one at a time."""
        output = self._llm(
            prompt,
            max_tokens=self.config.max_tokens or -1,
            temperature=self.config.temperature,
            top_p=self.config.top_p,
            stop=self.config.stop_sequences or None,
            stream=True,
        )

        for chunk in output:
            token = chunk["choices"][0]["text"]
            yield token

    def _generate_complete(self, prompt: str) -> str:
        """Generate complete response."""
        output = self._llm(
            prompt,
            max_tokens=self.config.max_tokens or -1,
            temperature=self.config.temperature,
            top_p=self.config.top_p,
            stop=self.config.stop_sequences or None,
            stream=False,
        )

        return output["choices"][0]["text"]

    def unload(self) -> None:
        """Unload the model from memory."""
        if self._llm is not None:
            del self._llm
            self._llm = None
