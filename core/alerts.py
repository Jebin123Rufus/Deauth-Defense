from rich.console import Console
from rich.panel import Panel
from rich.text import Text

console = Console()

def show_alert(message):
    text = Text(message, style="bold white")
    panel = Panel(
        text,
        title="[bold red]ALERT[/bold red]",
        border_style="red",
        subtitle="Immediate response needed"
    )
    console.print(panel)
