"""Providers command - list available LLM providers."""

import typer
from rich.console import Console
from rich.table import Table

from clilama.backends.factory import list_available_providers

console = Console()


def providers_command() -> None:
    """List all available LLM providers and their status."""
    providers = list_available_providers()

    table = Table(title="Available LLM Providers")
    table.add_column("Provider", style="cyan")
    table.add_column("Status", style="green")
    table.add_column("Model/Info", style="dim")
    table.add_column("Description")

    for provider_name, info in providers.items():
        # Status
        if info["available"]:
            status = "✓ Available"
            status_style = "green"
        else:
            status = "✗ Not configured"
            status_style = "red"

        # Model/Info
        if provider_name == "local":
            model_info = f"{len(info['models'])} models installed"
        else:
            model_info = info.get("model", "N/A")

        # Description
        description = info["description"]
        if not info["available"] and "requires" in info:
            description += f"\n[dim]Set: {info['requires']}[/dim]"

        table.add_row(
            provider_name,
            f"[{status_style}]{status}[/{status_style}]",
            model_info,
            description,
        )

    console.print(table)

    # Show examples
    console.print("\n[bold]Usage Examples:[/bold]")
    console.print("  clilama run tinylama \"Hello!\"                    [dim]# Local model[/dim]")
    console.print("  clilama run claude \"Hello!\" --provider anthropic [dim]# Claude API[/dim]")
    console.print("  clilama run gpt4 \"Hello!\" --provider openai      [dim]# OpenAI API[/dim]")
    console.print("  clilama run gemini \"Hello!\" --provider google    [dim]# Gemini API[/dim]")

    # Show configuration help
    console.print("\n[bold]Configuration:[/bold]")
    console.print("  Set API keys in .env file or environment variables:")
    console.print("  CLILAMA_ANTHROPIC_API_KEY=your_key_here")
    console.print("  CLILAMA_OPENAI_API_KEY=your_key_here")
    console.print("  CLILAMA_GOOGLE_API_KEY=your_key_here")
