from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.text import Text
from pathlib import Path

console = Console()

def run_config_wizard():
    console.clear()
    banner = Text("SPECTRA Configuration Wizard", style="bold cyan")
    console.print(Panel(banner, border_style="cyan", padding=(1, 2)))
    console.print("\n[bold]Setup Spectra[/bold]\n")
    
    env_path = Path(".env")
    env_content = []
    
    console.print("[bold cyan]AI Provider[/bold cyan]\n")
    console.print("  [1] Gemini (Recommended)")
    console.print("  [2] OpenAI")
    console.print("  [3] Anthropic")
    
    choice = Prompt.ask("\nSelect", choices=["1", "2", "3"], default="1")
    providers = {"1": ("Gemini", "GEMINI_API_KEY"), "2": ("OpenAI", "OPENAI_API_KEY"), "3": ("Anthropic", "ANTHROPIC_API_KEY")}
    name, env_var = providers[choice]
    
    key = Prompt.ask(f"Enter {name} API key", password=True)
    if key:
        env_content.append(f"{env_var}={key}")
    
    if env_content:
        with open(env_path, "w") as f:
            f.write("# SPECTRA Config\n")
            f.write("\n".join(env_content))
        console.print("\n[bold green]✓ Saved[/bold green]")
    
    console.print("\n[bold]Run 'spectra'[/bold]\n")
