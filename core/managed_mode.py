import subprocess
import threading
import time

from rich.console import Console

from config.settings import MANAGED_POLL_INTERVAL
from core.detector import detect_managed_disconnect

console = Console()


def _run_link_check(interface):
    try:
        result = subprocess.run(
            ["iw", "dev", interface, "link"],
            capture_output=True,
            text=True,
            timeout=5
        )
    except subprocess.SubprocessError:
        return "unknown"

    output = result.stdout.strip()
    if "Not connected." in output or not output:
        return "disconnected"

    return "connected"


def _monitor_link_state(interface, stop_event):
    last_state = None

    while not stop_event.is_set():
        state = _run_link_check(interface)

        if state == "disconnected":
            detect_managed_disconnect(interface, "Connection lost or deauthenticated")

        last_state = state
        time.sleep(MANAGED_POLL_INTERVAL)


def start_managed_monitoring(interface, callback, stop_event):
    console.print(f"[*] Starting managed-mode detection on {interface}", style="yellow")

    monitor_thread = threading.Thread(
        target=_monitor_link_state,
        args=(interface, stop_event),
        daemon=True
    )

    monitor_thread.start()

    return [monitor_thread]
