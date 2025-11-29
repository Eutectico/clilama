"""Main CLI application entry point."""

import typer
from rich.console import Console

from clilama import __version__

app = typer.Typer(
    name="clilama",
    help="A lightweight CLI environment for local LLMs",
    add_completion=False,
)
console = Console()


def version_callback(value: bool) -> None:
    """Print version and exit."""
    if value:
        console.print(f"clilama version {__version__}")
        raise typer.Exit()


@app.callback()
def main(
    version: bool = typer.Option(
        None,
        "--version",
        "-v",
        help="Show version and exit",
        callback=version_callback,
        is_eager=True,
    ),
) -> None:
    """clilama - A lightweight CLI environment for local LLMs."""
    pass


# Import commands to register them with the app
from clilama.cli import run, shell, models, providers  # noqa: E402

app.add_typer(models.app, name="models")
app.command(name="run")(run.run_command)
app.command(name="shell")(shell.shell_command)
app.command(name="providers")(providers.providers_command)


if __name__ == "__main__":
    app()
