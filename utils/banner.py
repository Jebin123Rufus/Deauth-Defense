from rich.console import Console
from rich.panel import Panel
from rich.text import Text

console = Console()

def show_banner():

    banner = r"""
        ▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄
        
                     📡
                  ╭────────╮
               ╭──╯        ╰──╮
            ╭──╯              ╰──╮
         ╭──╯                    ╰──╮
                     🔒

    ██████╗ ███████╗ █████╗ ██╗   ██╗████████╗██╗  ██╗
    ██╔══██╗██╔════╝██╔══██╗██║   ██║╚══██╔══╝██║  ██║
    ██║  ██║█████╗  ███████║██║   ██║   ██║   ███████║
    ██║  ██║██╔══╝  ██╔══██║██║   ██║   ██║   ██╔══██║
    ██████╔╝███████╗██║  ██║╚██████╔╝   ██║   ██║  ██║
    ╚═════╝ ╚══════╝╚═╝  ╚═╝ ╚═════╝    ╚═╝   ╚═╝  ╚═╝

██████╗ ███████╗███████╗███████╗███╗   ██╗███████╗███████╗
██╔══██╗██╔════╝██╔════╝██╔════╝████╗  ██║██╔════╝██╔════╝
██║  ██║█████╗  █████╗  █████╗  ██╔██╗ ██║███████╗█████╗
██║  ██║██╔══╝  ██╔══╝  ██╔══╝  ██║╚██╗██║╚════██║██╔══╝
██████╔╝███████╗██║     ███████╗██║ ╚████║███████║███████╗
╚═════╝ ╚══════╝╚═╝     ╚══════╝╚═╝  ╚═══╝╚══════╝╚══════╝

      Deauthentication Attack Detection & Defense
           Monitor • Detect • Analyze • Alert

▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄

"""

    styled_text = Text(banner, style="bold cyan")

    panel = Panel(
        styled_text,
        border_style="bright_blue",
        padding=(1, 2),
        title="[bold red]DEAUTH-DEFENSE[/bold red]",
        subtitle="[green]Wi-Fi Security Monitoring System[/green]"
    )

    console.print(panel)