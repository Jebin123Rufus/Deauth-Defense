import threading
from scapy.all import sniff

from core.managed_mode import start_managed_monitoring


def _monitor_sniff(interface, callback, stop_event):
    while not stop_event.is_set():
        sniff(
            iface=interface,
            prn=callback,
            store=False,
            timeout=1
        )


def start_sniffing(interface, callback, mode="monitor", stop_event=None):
    if stop_event is None:
        stop_event = threading.Event()

    if mode == "monitor":
        sniffer_thread = threading.Thread(
            target=_monitor_sniff,
            args=(interface, callback, stop_event),
            daemon=True
        )
        sniffer_thread.start()
        return sniffer_thread

    elif mode == "managed":
        return start_managed_monitoring(interface, callback, stop_event)

    else:
        raise ValueError(f"Unknown sniffing mode: {mode}")
