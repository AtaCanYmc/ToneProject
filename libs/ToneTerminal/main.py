import sys
import time
from bluetooth_utils import is_ble_device_connected_sync, connect_to_ble_device, tone_device_name
from utils import log


SCAN_RETRY_DELAY_SECONDS = 1
RECONNECT_DELAY_SECONDS = 3


def wait_for_device():
    if is_ble_device_connected_sync(tone_device_name):
        return
    log(f"Scanning for '{tone_device_name}' nearby...", "BLE")
    while True:
        time.sleep(SCAN_RETRY_DELAY_SECONDS)
        if is_ble_device_connected_sync(tone_device_name):
            return


def main():
    log(f"Starting ToneTerminal (target device: '{tone_device_name}')...", "INFO")
    try:
        while True:
            wait_for_device()
            log(f"Device '{tone_device_name}' found nearby. Establishing connection...", "BLE")
            connect_to_ble_device()
            log(f"Not connected. Scanning again in {RECONNECT_DELAY_SECONDS} seconds...", "BLE")
            time.sleep(RECONNECT_DELAY_SECONDS)
    except KeyboardInterrupt:
        log("ToneTerminal stopped by user. Exiting cleanly.", "INFO")
        sys.exit(0)
    except Exception as e:
        log(f"Fatal error in ToneTerminal runtime: {e}", "ERROR")
        sys.exit(1)


if __name__ == '__main__':
    main()
