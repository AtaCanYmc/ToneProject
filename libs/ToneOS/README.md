[Back to ToneProject](../../README.md)

# ToneOS

ToneOS is the ESP32 firmware for Tone. It reads the joystick, lights the LED ring and sends level changes over Bluetooth Low Energy.

## Build targets

| Environment | Board | X | Y | Switch | LED data | LEDs |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `esp32dev` (default) | ESP32 DevKit, WROOM-32 | `34` | `35` | `25` | `13` | 13 |
| `esp32-c3-devkitm-1` | ESP32-C3 DevKitM-1 | `3` | `4` | `5` | `10` | 11 |

See [Hardware](../../docs/hardware-architecture.md#wiring) for wiring and voltage limits.

## Build and flash

Install [PlatformIO](https://platformio.org/), then run these commands in `libs/ToneOS`.

```bash
# ESP32 DevKit
pio run
pio run --target upload

# ESP32-C3
pio run -e esp32-c3-devkitm-1
pio run -e esp32-c3-devkitm-1 --target upload

# Serial log
pio device monitor -b 115200
```

The serial log prints `ToneOS started` when setup is complete.

## Code map

| File | Responsibility |
| :--- | :--- |
| `src/main.cpp` | Pins, LED count and mode definitions |
| `src/ToneController.cpp` | Modes, angle-to-level mapping and the update loop |
| `src/JoyController.cpp` | Calibration, dead zone, angle and press detection |
| `src/PixelController.cpp` | LED ring output |
| `src/BluetoothController.cpp` | GATT service, advertising, notifications and host writes |

Headers are in `include/`. `CMakeLists.txt` is there for editor indexing. PlatformIO does the build.

## Known limits

- Starting volume and advertising after a disconnect are not yet tested on hardware.
- The brightness argument of `setMode` is stored but not applied.
- Mode changes are not sent until the next level change.
- Levels are lost when the board restarts. The client sends the volume again when it connects.

[Interaction and modes](../../docs/interaction-and-modes.md) and [Bluetooth protocol](../../docs/bluetooth-protocol.md) describe the behavior in detail.
