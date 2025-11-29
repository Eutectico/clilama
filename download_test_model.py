#!/usr/bin/env python3
"""Helper script to download a test model from HuggingFace."""

import sys
from pathlib import Path

# Add src to path so we can import clilama
sys.path.insert(0, str(Path(__file__).parent / "src"))

from clilama.models import ModelManager
from rich.console import Console

console = Console()

# Recommended test models from HuggingFace
RECOMMENDED_MODELS = {
    "tinylama": {
        "url": "https://huggingface.co/TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF/resolve/main/tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf",
        "name": "tinyllama",
        "size": "~600 MB",
        "description": "TinyLlama 1.1B - Small and fast, perfect for testing",
    },
    "phi2": {
        "url": "https://huggingface.co/TheBloke/phi-2-GGUF/resolve/main/phi-2.Q4_K_M.gguf",
        "name": "phi2",
        "size": "~1.6 GB",
        "description": "Phi-2 2.7B - Better quality, still lightweight",
    },
    "qwen-0.5b": {
        "url": "https://huggingface.co/Qwen/Qwen2-0.5B-Instruct-GGUF/resolve/main/qwen2-0_5b-instruct-q4_k_m.gguf",
        "name": "qwen-0.5b",
        "size": "~350 MB",
        "description": "Qwen 0.5B - Smallest option, very fast",
    },
}


def main():
    console.print("[bold cyan]🦙 clilama - Test Model Downloader[/bold cyan]\n")

    # Show available models
    console.print("[bold]Available test models:[/bold]\n")
    for key, info in RECOMMENDED_MODELS.items():
        console.print(f"  [green]{key}[/green] - {info['description']}")
        console.print(f"    Size: {info['size']}\n")

    # Ask user which model to download
    console.print("[bold]Which model would you like to download?[/bold]")
    console.print("Enter model name (or 'all' to download all): ", end="")
    choice = input().strip().lower()

    if choice == "all":
        models_to_download = list(RECOMMENDED_MODELS.keys())
    elif choice in RECOMMENDED_MODELS:
        models_to_download = [choice]
    else:
        console.print(f"[red]Error:[/red] Unknown model '{choice}'")
        return 1

    # Download selected models
    model_manager = ModelManager()

    for model_key in models_to_download:
        info = RECOMMENDED_MODELS[model_key]
        console.print(f"\n[bold green]Downloading {info['name']}...[/bold green]")
        console.print(f"Source: {info['url']}")

        try:
            model_path = model_manager.install_from_url(info["url"], info["name"])
            console.print(f"[green]✓[/green] Successfully installed: {model_path}")
        except Exception as e:
            console.print(f"[red]✗[/red] Failed to download: {e}")
            return 1

    # Show how to use the model
    console.print("\n[bold green]Success![/bold green]")
    console.print("\n[bold]To use the model, run:[/bold]")

    if len(models_to_download) == 1:
        model_name = RECOMMENDED_MODELS[models_to_download[0]]["name"]
        console.print(f'  clilama run {model_name} "Hello, how are you?"')
        console.print(f"  clilama shell {model_name}")
    else:
        console.print("  clilama models list")
        console.print("  clilama run <model-name> \"Your prompt here\"")

    return 0


if __name__ == "__main__":
    sys.exit(main())
