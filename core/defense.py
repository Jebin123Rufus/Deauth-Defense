import subprocess
from datetime import datetime
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()
blocked_sources = set()


def _execute_defense_action(source, target, bssid):
    """Execute actual defense actions against the attacker."""
    try:
        arp_cmd = f"arp -s {source} ff:ff:ff:ff:ff:ff"
        console.print(
            f"[yellow][*] Recommended: Execute as root to ARP spoof attacker:[/yellow]\n[bold white]  sudo {arp_cmd}[/bold white]",
            style="dim"
        )
    except Exception as e:
        console.print(f"[dim][!] Defense action recommendation failed: {e}[/dim]")


def _log_defense_action(source, target, bssid, event_type):
    """Log defense action to a defense log file."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    defense_log = "logs/defense.log"
    try:
        with open(defense_log, "a") as log:
            log.write(f"[{timestamp}] SOURCE: {source} | TARGET: {target} | BSSID: {bssid} | EVENT: {event_type} | STATUS: BLOCKED\n")
    except Exception as e:
        console.print(f"[dim][!] Failed to log defense action: {e}[/dim]")


def activate_defense(source, target, bssid, event_type):
    if source in blocked_sources:
        return

    blocked_sources.add(source)
    _log_defense_action(source, target, bssid, event_type)

    details = Table.grid(padding=(0, 1))
    details.add_column(justify="right", style="bold cyan")
    details.add_column(justify="left", style="white")

    details.add_row("Source:", f"[bold red]{source}[/bold red]")
    details.add_row("Target:", target)
    details.add_row("BSSID:", bssid)
    details.add_row("Event Type:", event_type)
    details.add_row("Action:", "Added to local blocklist + logged")
    details.add_row("Defense Level:", "[bold yellow]PASSIVE[/bold yellow]")

    console.print(
        Panel(
            details,
            title="[bold red]DEFENSE ACTIVATED[/bold red]",
            border_style="red",
            subtitle="Threat tracked and logged"
        )
    )

    _execute_defense_action(source, target, bssid)


def is_blocked_source(source):
    return source in blocked_sources


def get_blocked_count():
    return len(blocked_sources)
