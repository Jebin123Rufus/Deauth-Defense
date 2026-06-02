from scapy.layers.dot11 import Dot11Deauth, Dot11Disas
from collections import defaultdict
import time

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from config.settings import (
    DEAUTH_THRESHOLD,
    TIME_WINDOW,
    MANAGED_DISCONNECT_THRESHOLD,
    MANAGED_TIME_WINDOW
)
from core.alerts import show_alert
from core.defense import activate_defense, is_blocked_source
from core.packet_logger import log_attack

console = Console()
attack_tracker = defaultdict(list)
alert_state = {}


def reset_attack_tracker():
    attack_tracker.clear()
    alert_state.clear()


def _alert_level(event_count, threshold):
    if event_count < threshold:
        return 0
    if event_count < threshold * 2:
        return 1
    if event_count < threshold * 3:
        return 2
    return 3


def _alert_style(level):
    if level == 1:
        return {"title": "SUSPICIOUS ACTIVITY", "border": "yellow", "subtitle": "Potential attack threshold reached"}
    if level == 2:
        return {"title": "HIGH RISK ATTACK", "border": "orange1", "subtitle": "Threat severity increasing"}
    return {"title": "CRITICAL ATTACK", "border": "red", "subtitle": "Immediate response required"}


def _track_event(key, source, target, bssid, event_type, threshold, time_window):
    if is_blocked_source(source):
        return

    current_timestamp = time.time()
    attack_tracker[key].append(current_timestamp)
    attack_tracker[key] = [
        timestamp
        for timestamp in attack_tracker[key]
        if current_timestamp - timestamp <= time_window
    ]

    event_count = len(attack_tracker[key])
    level = _alert_level(event_count, threshold)
    last_level = alert_state.get(key, 0)

    summary = Table.grid(padding=(0, 1))
    summary.add_column(justify="right", style="bold cyan")
    summary.add_column(justify="left", style="white")
    summary.add_row("Event:", f"[bold yellow]{event_type}[/bold yellow]")
    summary.add_row("Source:", f"[bold bright_white]{source}[/bold bright_white]")
    summary.add_row("Target:", target)
    summary.add_row("BSSID:", bssid)
    summary.add_row("Count:", f"[bold red]{event_count}[/bold red]")

    console.print(
        Panel(
            summary,
            title=f"[bold cyan]{event_type.upper()} DETECTION[/bold cyan]",
            subtitle=f"{event_count} packet(s) in the last {time_window} seconds",
            border_style="bright_blue"
        )
    )

    if level > 0 and level > last_level:
        style = _alert_style(level)
        alert_message = f"""
{style['title']} detected

Source : {source}
Target : {target}
BSSID  : {bssid}
Packets: {event_count}
Level  : {level}
"""

        show_alert(alert_message)
        log_attack(alert_message)
        activate_defense(source, target, bssid, event_type)
        alert_state[key] = level

        console.print(
            Panel(
                f"[bold cyan]Event:[/bold cyan] {event_type}\n[bold cyan]Count:[/bold cyan] {event_count}\n[bold cyan]Source:[/bold cyan] {source}",
                title="[bold yellow]DETECTION LOG[/bold yellow]",
                border_style="yellow"
            )
        )

    if level == 0:
        alert_state[key] = 0


def detect_deauth(packet):
    if not (packet.haslayer(Dot11Deauth) or packet.haslayer(Dot11Disas)):
        return

    source = packet.addr2 or "unknown"
    target = packet.addr1 or "unknown"
    bssid = packet.addr3 or "unknown"
    event_type = "Deauthentication" if packet.haslayer(Dot11Deauth) else "Disassociation"
    key = f"{source}|{target}|{bssid}|{event_type}"

    _track_event(
        key,
        source,
        target,
        bssid,
        event_type,
        DEAUTH_THRESHOLD,
        TIME_WINDOW
    )


def detect_managed_disconnect(interface, status):
    source = interface
    target = "managed-mode"
    bssid = status
    event_type = "Managed Disconnect"
    key = f"{source}|{event_type}"

    _track_event(
        key,
        source,
        target,
        bssid,
        event_type,
        MANAGED_DISCONNECT_THRESHOLD,
        MANAGED_TIME_WINDOW
    )
