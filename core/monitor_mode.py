import os
import re
import shutil
import subprocess
from rich.console import Console

console = Console()


def _run_command(command, **kwargs):
    if os.geteuid() == 0:
        return subprocess.run(command, **kwargs)

    return subprocess.run(["sudo"] + command, **kwargs)


def interface_exists(interface):
    return subprocess.run(
        ["ip", "link", "show", interface],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    ).returncode == 0


def _parse_monitor_interface(output, interface):
    match = re.search(r"(\w+mon)", output)
    if match:
        return match.group(1)

    if interface.endswith("mon"):
        return interface

    return f"{interface}mon"


def enable_monitor_mode(interface):
    console.print(f"[*] Enabling monitor mode on {interface}", style="yellow")

    _run_command(
        ["airmon-ng", "check", "kill"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    result = _run_command(
        ["airmon-ng", "start", interface],
        capture_output=True,
        text=True
    )

    monitor_interface = _parse_monitor_interface(result.stdout, interface)
    if not interface_exists(monitor_interface):
        monitor_interface = f"{interface}mon"

    console.print("[+] Monitor mode enabled", style="bold green")
    return monitor_interface


def disable_monitor_mode(interface):
    console.print("\n[*] Disabling monitor mode...", style="yellow")

    _run_command(
        ["airmon-ng", "stop", interface],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    console.print("[*] Restarting NetworkManager...", style="yellow")

    if shutil.which("systemctl"):
        _run_command(
            ["systemctl", "restart", "NetworkManager"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

        _run_command(
            ["systemctl", "restart", "wpa_supplicant"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

    console.print("[+] Internet connection restored", style="bold green")
