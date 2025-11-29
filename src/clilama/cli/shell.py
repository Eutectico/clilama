"""Shell command - interactive chat mode."""

from typing import Optional
import typer
from rich.console import Console
from rich.prompt import Prompt

from clilama.backends.factory import BackendFactory
from clilama.config import get_settings

console = Console()


def shell_command(
    model: str = typer.Argument(..., help="Model name or provider (tinylama, claude, gpt4, gemini)"),
    provider: Optional[str] = typer.Option(None, "--provider", "-p", help="Provider: local, anthropic, openai, google"),
    temperature: Optional[float] = typer.Option(None, "--temperature", "-t", help="Sampling temperature"),
) -> None:
    """
    Start an interactive shell session with a model.

    Examples:
        clilama shell tinylama                    # Local model
        clilama shell claude --provider anthropic # Claude API
        clilama shell gpt4 --provider openai      # OpenAI API
    """
    settings = get_settings()

    # Start interactive session
    console.print(f"[bold green]Starting shell with:[/bold green] {model}")
    console.print("[dim]Type 'exit' or press Ctrl+D to quit[/dim]\n")

    try:
        with console.status("[bold green]Initializing..."):
            backend = BackendFactory.create_backend(
                model_or_provider=model,
                provider=provider,
                temperature=temperature,
            )
            backend.load()

        while True:
            try:
                prompt = Prompt.ask("\n[bold blue]You[/bold blue]")

                if prompt.lower() in ["exit", "quit"]:
                    break

                console.print("[bold green]Assistant[/bold green]: ", end="")

                for token in backend.generate(prompt, stream=True):
                    console.print(token, end="")

                console.print()  # Final newline

            except (EOFError, KeyboardInterrupt):
                console.print("\n[dim]Exiting...[/dim]")
                break

    except ValueError as e:
        console.print(f"\n[red]Error:[/red] {e}")
        raise typer.Exit(1)
    except Exception as e:
        console.print(f"\n[red]Error:[/red] {e}")
        raise typer.Exit(1)
    finally:
        if 'backend' in locals():
            backend.unload()
