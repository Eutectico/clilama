"""Run command - execute a single prompt."""

import sys
from typing import Optional
import typer
from rich.console import Console

from clilama.backends.factory import BackendFactory
from clilama.config import get_settings

console = Console()


def run_command(
    model: str = typer.Argument(..., help="Model name or provider (tinylama, claude, gpt4, gemini)"),
    prompt: Optional[str] = typer.Argument(None, help="Prompt text (or read from stdin)"),
    provider: Optional[str] = typer.Option(None, "--provider", "-p", help="Provider: local, anthropic, openai, google"),
    temperature: Optional[float] = typer.Option(None, "--temperature", "-t", help="Sampling temperature"),
    max_tokens: Optional[int] = typer.Option(None, "--max-tokens", "-m", help="Maximum tokens to generate"),
    no_stream: bool = typer.Option(False, "--no-stream", help="Disable streaming output"),
) -> None:
    """
    Run a model with a single prompt.

    Examples:
        clilama run tinylama "Hello!"                    # Local model
        clilama run claude "Hello!" --provider anthropic # Claude API
        clilama run gpt4 "Hello!" --provider openai      # OpenAI API
        clilama run gemini "Hello!" --provider google    # Gemini API
    """
    settings = get_settings()

    # Get prompt from argument or stdin
    if prompt is None:
        if not sys.stdin.isatty():
            prompt = sys.stdin.read().strip()
        else:
            console.print("[red]Error:[/red] No prompt provided and stdin is empty")
            raise typer.Exit(1)

    # Create backend using factory
    try:
        with console.status("[bold green]Initializing..."):
            backend = BackendFactory.create_backend(
                model_or_provider=model,
                provider=provider,
                temperature=temperature,
                max_tokens=max_tokens,
            )
            backend.load()

        stream = not no_stream
        output = backend.generate(prompt, stream=stream)

        if stream:
            for token in output:
                console.print(token, end="")
            console.print()  # Final newline
        else:
            console.print(output)

    except ValueError as e:
        console.print(f"[red]Error:[/red] {e}")
        raise typer.Exit(1)
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")
        raise typer.Exit(1)
    finally:
        if 'backend' in locals():
            backend.unload()
