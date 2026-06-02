from scapy.layers.dot11 import Dot11, Dot11Deauth
from unittest.mock import patch

from config.settings import DEAUTH_THRESHOLD, MANAGED_DISCONNECT_THRESHOLD
from core.detector import detect_deauth, detect_managed_disconnect, reset_attack_tracker


def test_detect_deauth_threshold_alert():
    reset_attack_tracker()
    fake_packet = (
        Dot11(
            addr1="FF:FF:FF:FF:FF:FF",
            addr2="AA:BB:CC:DD:EE:FF",
            addr3="11:22:33:44:55:66"
        ) / Dot11Deauth(reason=7)
    )

    with patch("core.detector.show_alert") as show_alert_mock, patch("core.detector.log_attack") as log_attack_mock:
        for _ in range(DEAUTH_THRESHOLD):
            detect_deauth(fake_packet)

        assert show_alert_mock.called, "Expected show_alert to be called after threshold"
        assert log_attack_mock.called, "Expected log_attack to be called after threshold"


def test_detect_managed_disconnect_alert():
    reset_attack_tracker()

    with patch("core.detector.show_alert") as show_alert_mock, patch("core.detector.log_attack") as log_attack_mock:
        for _ in range(MANAGED_DISCONNECT_THRESHOLD):
            detect_managed_disconnect("wlan0", "Connection lost")

        assert show_alert_mock.called, "Expected show_alert to be called for managed disconnects"
        assert log_attack_mock.called, "Expected log_attack to be called for managed disconnects"
