"""Model management commands."""

from pathlib import Path
from typing import Optional
import typer
from rich.console import Console
from rich.table import Table

from clilama.models import ModelManager
from clilama.config import get_settings

app = typer.Typer(help="Manage local models")
console = Console()


@app.command("list")
def list_models() -> None:
    """List all installed models."""
    settings = get_settings()
    model_manager = ModelManager(settings.models_dir)

    models = model_manager.list_models()

    if not models:
        console.print("[yellow]No models installed[/yellow]")
        console.print(f"Models directory: {settings.models_dir}")
        return

    table = Table(title="Installed Models")
    table.add_column("Model Name", style="cyan")
    table.add_column("Path", style="dim")

    for model_name in models:
        model_path = model_manager.get_model_path(model_name)
        table.add_row(model_name, str(model_path))

    console.print(table)


@app.command("install")
def install_model(
    source: str = typer.Argument(..., help="URL or local path to model file"),
    name: Optional[str] = typer.Option(None, "--name", "-n", help="Name for the model"),
) -> None:
    """Install a model from a URL or local path."""
    settings = get_settings()
    model_manager = ModelManager(settings.models_dir)

    try:
        # Check if source is a URL or local path
        if source.startswith(("http://", "https://")):
            console.print(f"[bold green]Downloading model from:[/bold green] {source}")
            model_path = model_manager.install_from_url(source, name)
        else:
            source_path = Path(source)
            if not source_path.exists():
                console.print(f"[red]Error:[/red] File not found: {source}")
                raise typer.Exit(1)

            console.print(f"[bold green]Installing model from:[/bold green] {source}")
            model_path = model_manager.install_from_path(source_path, name)

        console.print(f"[green]✓[/green] Model installed: {model_path.stem}")

    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")
        raise typer.Exit(1)


@app.command("remove")
def remove_model(
    model: str = typer.Argument(..., help="Model name to remove"),
    force: bool = typer.Option(False, "--force", "-f", help="Skip confirmation"),
) -> None:
    """Remove an installed model."""
    settings = get_settings()
    model_manager = ModelManager(settings.models_dir)

    # Check if model exists
    if model_manager.get_model_path(model) is None:
        console.print(f"[red]Error:[/red] Model '{model}' not found")
        raise typer.Exit(1)

    # Confirm deletion
    if not force:
        confirm = typer.confirm(f"Remove model '{model}'?")
        if not confirm:
            console.print("[dim]Cancelled[/dim]")
            return

    # Remove model
    if model_manager.remove_model(model):
        console.print(f"[green]✓[/green] Model removed: {model}")
    else:
        console.print(f"[red]Error:[/red] Failed to remove model")
        raise typer.Exit(1)


@app.command("info")
def show_info() -> None:
    """Show model storage location and configuration."""
    settings = get_settings()
    model_manager = ModelManager(settings.models_dir)

    console.print("[bold cyan]clilama Configuration[/bold cyan]\n")

    # Models directory
    console.print(f"[bold]Models Directory:[/bold] {settings.models_dir}")
    console.print(f"  Exists: {'✓ Yes' if settings.models_dir.exists() else '✗ No'}")

    if settings.models_dir.exists():
        # Calculate total size
        total_size = sum(f.stat().st_size for f in settings.models_dir.glob("*.gguf"))
        total_size += sum(f.stat().st_size for f in settings.models_dir.glob("*.bin"))
        size_gb = total_size / (1024**3)
        console.print(f"  Total Size: {size_gb:.2f} GB")

    # Count models
    model_count = len(model_manager.list_models())
    console.print(f"  Installed Models: {model_count}")

    # Default settings
    console.print(f"\n[bold]Default Settings:[/bold]")
    console.print(f"  Temperature: {settings.default_temperature}")
    console.print(f"  Top-p: {settings.default_top_p}")
    console.print(f"  Context Size: {settings.default_context_size}")
    console.print(f"  Max Tokens: {settings.default_max_tokens or 'unlimited'}")
    console.print(f"  Stream Output: {settings.stream_output}")

    # Environment variables
    console.print(f"\n[bold]Configuration Source:[/bold]")
    console.print(f"  Override with environment variables (prefix: CLILAMA_)")
    console.print(f"  Or create a .env file in your project directory")

    console.print(f"\n[dim]To change models directory:[/dim]")
    console.print(f"  export CLILAMA_MODELS_DIR=/your/custom/path")
    console.print(f"  or add to .env: CLILAMA_MODELS_DIR=/your/custom/path")
