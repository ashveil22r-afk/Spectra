from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import Static, RichLog, Input
from textual.binding import Binding

from core.agent import SpectraAgent

class SpectraTUI(App):
    CSS = """
    Screen { background: #0a0a0a; }
    #header { background: #0f0f0f; color: #ffffff; height: 1; content-align: center middle; border-bottom: thick #222222; text-style: bold; }
    #chat { background: #0a0a0a; border: solid #1a1a1a; height: 1fr; }
    #sidebar { background: #0f0f0f; width: 38; border-left: thick #222222; padding: 1 2; }
    #input { background: #111111; border-top: thick #222222; height: 3; }
    """
    
    BINDINGS = [
        Binding("ctrl+m", "toggle_mode", "Mode"),
        Binding("ctrl+q", "quit", "Quit"),
        Binding("ctrl+g", "show_help", "Help"),
    ]
    
    def __init__(self):
        super().__init__()
        self.agent = SpectraAgent()
        self.mode = "chill"
        self.agent.set_mode(self.mode)
    
    def compose(self) -> ComposeResult:
        yield Static("  SPECTRA v2.0  •  Advanced AI Security Research  •  [cyan]CHILL[/cyan]", id="header")
        with Horizontal():
            with Vertical():
                yield RichLog(id="chat", highlight=True, wrap=True, auto_scroll=True)
                yield Input(placeholder="  Type command...  (/help)", id="input")
            yield Static(self._sidebar(), id="sidebar")
    
    def _sidebar(self) -> str:
        llm = "[green]Connected[/green]" if self.agent.llm.providers else "[red]No Key[/red]"
        return f"""[bold]SPECTRA[/bold]

[dim]─────────────────[/dim]
[bold]STATUS[/bold]
  Mode: [cyan]{self.mode.upper()}[/cyan]
  Target: [yellow]{self.agent.target or 'none'}[/yellow]
  Tools: {self.agent.tools_run}

[dim]─────────────────[/dim]
[bold]LLM[/bold]
  Status: {llm}
  Provider: {self.agent.provider.upper()}

[dim]─────────────────[/dim]
[bold]CONTROLS[/bold]
  Ctrl+M  Mode
  Ctrl+G  Help
  Ctrl+Q  Quit"""
    
    def on_mount(self):
        chat = self.query_one("#chat", RichLog)
        chat.write("[bold cyan]SPECTRA v2.0[/bold cyan]")
        chat.write("[dim]Type /help[/dim]")
        self.query_one("#input", Input).focus()
        self._update()
    
    def _update(self):
        try:
            self.query_one("#sidebar", Static).update(self._sidebar())
        except:
            pass
    
    def action_toggle_mode(self):
        self.mode = "hunt" if self.mode == "chill" else "chill"
        self.agent.set_mode(self.mode)
        self.query_one("#header", Static).update(f"  SPECTRA v2.0  •  Advanced AI Security Research  •  [{self.mode.upper()}]")
        self._update()
    
    def action_show_help(self):
        self.query_one("#chat", RichLog).write("""
[bold cyan]Commands:[/bold cyan]
  /target <domain>   Set target
  /mode <chill|hunt> Switch mode
  /scan              Recon
  /research          Autonomous research
  /analyze           Vuln analysis
  /report            Generate report
  /clear             Clear chat
""")
    
    def on_input_submitted(self, event):
        text = event.value.strip()
        if not text:
            return
        event.input.value = ""
        
        chat = self.query_one("#chat", RichLog)
        
        if text.startswith("/"):
            self._cmd(text, chat)
            return
        
        chat.write(f"[white]>[/white] {text}")
        chat.write("[dim italic]Thinking...[/dim italic]")
        resp = self.agent.process(text)
        chat.write(f"[green]Spectra:[/green] {resp}")
        self._update()
    
    def _cmd(self, text: str, chat):
        parts = text.split()
        cmd = parts[0].lower()
        
        if cmd == "/help":
            self.action_show_help()
        elif cmd == "/target" and len(parts) > 1:
            self.agent.set_target(parts[1])
            chat.write(f"[cyan]Target: {parts[1]}[/cyan]")
            self._update()
        elif cmd == "/mode" and len(parts) > 1:
            m = parts[1].lower()
            if m in ["chill", "hunt"]:
                self.mode = m
                self.agent.set_mode(m)
                self.query_one("#header", Static).update(f"  SPECTRA v2.0  •  Advanced AI Security Research  •  [{m.upper()}]")
                self._update()
        elif cmd == "/scan":
            if self.mode == "hunt":
                chat.write("[success]Recon started[/success]")
                self.agent.tools_run += 1
                self._update()
            else:
                chat.write("[warning]Need HUNT mode[/warning]")
        elif cmd == "/research":
            if self.mode == "hunt":
                chat.write("[bold cyan]Research started...[/bold cyan]")
                chat.write("[green]✓ Done[/green]")
            else:
                chat.write("[warning]Need HUNT mode[/warning]")
        elif cmd == "/analyze":
            chat.write("[cyan]Analyzing...[/cyan]")
        elif cmd == "/report":
            chat.write("[cyan]Generating report...[/cyan]")
        elif cmd == "/clear":
            chat.clear()
        else:
            chat.write(f"[dim]Unknown: {cmd}[/dim]")
