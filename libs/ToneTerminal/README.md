[Back to ToneProject](../../README.md)

# ToneTerminal

ToneTerminal is the desktop client for Tone. It connects to the device over Bluetooth Low Energy and applies volume changes to macOS or Windows.

## Requirements

- Python 3.10 or newer
- macOS or Windows
- A Bluetooth Low Energy adapter
- A board running [ToneOS](../ToneOS/README.md)

## Install and run

```bash
cd libs/ToneTerminal
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python3 main.py
```

ToneTerminal scans until it finds the device. A successful start looks like this:

```text
[2026-11-18 15:20:00] [INFO]: Starting ToneTerminal (target device: 'Tone Equalizer')...
[2026-11-18 15:20:05] [INFO]: Device found: Tone Equalizer - XX:XX:XX:XX:XX:XX
[2026-11-18 15:20:05] [BLE]: Device 'Tone Equalizer' found nearby. Establishing connection...
[2026-11-18 15:20:05] [INFO]: Current host volume: 65%
[2026-11-18 15:20:06] [INFO]: Connected to Tone Equalizer (XX:XX:XX:XX:XX:XX)
[2026-11-18 15:20:06] [INFO]: Listening for tone notifications...
```

If the connection closes, ToneTerminal waits 3 seconds and scans again. Press `Ctrl+C` to stop.

## Configure

The defaults match ToneOS. To change them, copy `.env.example` to `.env` and edit the values.

| Variable | Default | Purpose |
| :--- | :--- | :--- |
| `DEVICE_NAME` | `Tone Equalizer` | Matches any advertised name that contains this text |
| `CHARACTERISTIC_UUID` | `abcdefab-1234-1234-1234-abcdefabcdef` | Reserved. The client uses the first characteristic that supports notifications. |
| `SERVICE_UUID` | `12345678-1234-1234-1234-1234567890ab` | Reserved. Not used to filter devices. |

## Test

The tests use Python's `unittest` and need no hardware.

```bash
python3 -m unittest discover tests
```

## Known limits

- Bass and treble changes are logged and not applied.
- Reconnecting is not yet tested on hardware.
- Linux is not supported for volume control.

[Bluetooth protocol](../../docs/bluetooth-protocol.md) documents the messages and the system calls behind volume control.
