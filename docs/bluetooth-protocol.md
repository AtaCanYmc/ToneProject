# Bluetooth protocol

Tone is a Bluetooth Low Energy peripheral with one GATT service and one characteristic. A client connects, subscribes to notifications and receives a JSON message each time the level changes.

## Service

The device advertises as `Tone Equalizer`.

| Item | UUID | Properties |
| :--- | :--- | :--- |
| Service | `12345678-1234-1234-1234-1234567890ab` | |
| Characteristic | `abcdefab-1234-1234-1234-abcdefabcdef` | Read, write, notify |
| Client configuration descriptor | `00002902-0000-1000-8000-00805f9b34fb` | Read, write |

These are placeholder-style UUIDs. Replace them in [`BluetoothController.h`](../libs/ToneOS/include/BluetoothController.h) before you ship a device based on this code.

The characteristic has no pairing or encryption requirement. Any nearby client can connect, read and write.

## Connection sequence

![The host scans, connects, writes its current volume and enables notifications. The device then sends a JSON notification each time the level changes, and the host sets the system volume.](../assets/diagrams/ble-handshake-sequence.svg)

## Messages

### Level change, device to host

ToneOS sends a UTF-8 JSON object when the level of the active mode changes. All values are strings.

```json
{"mode": "Volume", "value": "78", "r": "255", "g": "255", "b": "180"}
```

| Field | Value |
| :--- | :--- |
| `mode` | `Volume`, `Bass` or `Treble` |
| `value` | `0` to `100` |
| `r`, `g`, `b` | LED color of the mode, each `0` to `255` |

The message is longer than 20 bytes, so the connection needs an MTU above the BLE default of 23. ToneTerminal leaves this to the operating system. A client that receives cut-off JSON should request a larger MTU.

Pressing the saddle to change mode does not send a message. The client learns the new mode from the next level change.

### Starting volume, host to device

```text
vol:65
```

ToneTerminal writes this once after it connects. The number is the computer's volume from 0 to 100.

ToneOS sets the level of the volume mode to this number and limits it to 0 to 100. The LED ring changes only if volume is the active mode. ToneOS does not send a notification in reply, and it ignores a write in any other format. Bass and treble start at 0 when the board starts.

> [!NOTE]
> Starting volume and reconnecting are not yet tested on hardware.

## Disconnecting

ToneOS advertises again after a client disconnects. When the connection closes or fails, ToneTerminal waits 3 seconds, then scans until it finds the device. It sends the starting volume again each time it connects.

## How the client applies volume

ToneTerminal limits every value to 0 to 100 before it uses it.

On macOS it runs AppleScript:

```bash
osascript -e "set volume output volume 65"
osascript -e "output volume of (get volume settings)"
```

On Windows it calls the Core Audio endpoint through `pycaw`:

```python
volume_control.SetMasterVolumeLevelScalar(volume / 100.0, None)
```

Bass and treble messages are written to the log with the level `EQ`. Neither operating system exposes a system-wide equalizer through these interfaces, so applying them needs an audio driver or a separate equalizer application.
