from scapy.layers.dot11 import Dot11, Dot11Deauth
from core.detector import detect_deauth

print("[*] Simulating Deauthentication Attack...\n")

for i in range(25):

    fake_packet = (
        Dot11(
            addr1="FF:FF:FF:FF:FF:FF",
            addr2="AA:BB:CC:DD:EE:FF",
            addr3="11:22:33:44:55:66"
        ) / Dot11Deauth(reason=7)
    )

    detect_deauth(fake_packet)

print("\n[+] Test Completed")