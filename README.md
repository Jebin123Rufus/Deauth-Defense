# Deauth-Defense - RUFUZZ

## Overview

Deauth-Defense is a Linux-based Wi-Fi protection utility designed to detect deauthentication and disassociation attacks. It supports both:

- **Monitor mode** — captures raw 802.11 frames for direct deauth/disassociation detection.
- **Managed mode** — observes normal client connectivity and detects repeated disconnect events when monitor mode is unavailable.

This tool is built with Python and Scapy, and it includes a personalized `rufuzz` command launcher for easy execution.

## What this tool does

- Detects deauthentication packets in monitor mode
- Detects disassociation packets as an additional attack indicator
- Tracks repeated disconnect events in managed mode
- Emits real-time styled alerts for suspicious activity
- Uses tiered alert ranges based on event count
- Activates local defense actions when an attack is detected
- Logs detected incidents to `logs/attacks.log`
- Restores network state after monitor-mode operation
- Provides a custom command entrypoint (`rufuzz`) for consistent use

## Features

- Monitor mode automation
- Managed-mode detection fallback
- Configurable interface selection
- Threshold-based attack classification
- CLI-driven mode switching
- System-wide `rufuzz` command installation

## Requirements

- Linux
- Wireless adapter supporting monitor mode for monitor-mode detection
- Python 3
- `airmon-ng`, `iw`
- Optional: NetworkManager for automatic recovery after monitor mode

## Installation

```bash
git clone <repo>
cd Deauth-Defense
chmod +x setup.sh
./setup.sh
```

The installer will:

1. Install required system packages
2. Install Python dependencies from `requirements.txt`
3. Make the local `rufuzz` launcher executable
4. Create a system-wide symlink at `/usr/local/bin/rufuzz`

## Running the tool

### Using the local launcher

```bash
./rufuzz --mode monitor --interface wlan0
```

### Using the system command

```bash
rufuzz --mode monitor --interface wlan0
```

### Switching detection modes

- **Monitor mode:** direct packet capture and attack detection
- **Managed mode:** connectivity-based detection when monitor mode is not available

```bash
rufuzz --mode monitor --interface wlan0
rufuzz --mode managed --interface wlan0
```

## Example commands

Monitor mode (default):

```bash
rufuzz --mode monitor --interface wlan0
```

Managed mode:

```bash
rufuzz --mode managed --interface wlan0
```

## Notes

- Use `sudo` if the tool requires root access for interface mode switching.
- In monitor mode, `rufuzz` will enable monitor mode on the selected interface and restore it when the tool exits.
- Managed mode works with standard managed interfaces and does not require monitor mode.
- To exit cleanly, type `y` when prompted by `press y to exit rufuzz:`.
