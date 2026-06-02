import argparse
import threading

from rich.console import Console
from rich.panel import Panel

from utils.banner import show_banner
from config.settings import (
    DEFAULT_MODE,
    MODE_CHOICES,
    INTERFACE
)

from core.monitor_mode import (
    enable_monitor_mode,
    disable_monitor_mode
)
from core.sniffer import start_sniffing
from core.detector import detect_deauth

console = Console()


def main():

    show_banner()

    parser = argparse.ArgumentParser(
        description="Wi-Fi Deauth Defense Tool with monitor and managed mode detection"
    )
    parser.add_argument(
        "-m",
        "--mode",
        choices=MODE_CHOICES,
        default=DEFAULT_MODE,
        help="Detection mode to use"
    )
    parser.add_argument(
        "-i",
        "--interface",
        default=INTERFACE,
        help="Wireless interface to use for detection"
    )

    args = parser.parse_args()
    mode = args.mode
    interface = args.interface
    monitor_interface = None
    display_interface = interface
    stop_event = threading.Event()
    sniffer_worker = None

    try:
        if mode == "monitor":
            monitor_interface = enable_monitor_mode(interface)
            display_interface = monitor_interface

        console.print(
            Panel.fit(
                f"""
[+] Mode              : {mode.upper()}
[+] Interface         : {display_interface}
[+] Status            : ACTIVE
[+] Detection Engine  : RUNNING
                """,
                title="[bold cyan]DEAUTH-DEFENSE[/bold cyan]",
                border_style="bright_blue"
            )
        )

        sniffer_worker = start_sniffing(
            display_interface,
            detect_deauth,
            mode=mode,
            stop_event=stop_event
        )

        console.print("\n[bold green]Monitoring active. Press 'y' to exit.[/bold green]\n")

        while not stop_event.is_set():
            try:
                command = input("Press [y] to exit rufuzz: ").strip().lower()
            except (EOFError, KeyboardInterrupt):
                stop_event.set()
                break

            if command == "y":
                console.print("\n[+] Exiting rufuzz...", style="bold cyan")
                stop_event.set()
                break

    except KeyboardInterrupt:
        console.print("\n[!] CTRL + C detected...", style="bold yellow")

    except Exception as error:
        console.print(f"\n[ERROR] {error}", style="bold red")

    finally:
        if sniffer_worker:
            if isinstance(sniffer_worker, (list, tuple)):
                for thread in sniffer_worker:
                    thread.join(timeout=3)
            else:
                sniffer_worker.join(timeout=3)

        if monitor_interface:
            disable_monitor_mode(monitor_interface)
            console.print("\n[+] Network restored successfully", style="bold green")

        console.print("[+] Tool exited safely", style="bold cyan")


if __name__ == "__main__":
    main()