<div align="center">

<img src="assets/renders/tone-hero-desktop.jpg" width="100%" alt="Tone on a desk beside a laptop: a silver saddle-shaped control on a stepped metal base, lit by a white LED ring" />

<h3>A desktop sound controller you turn by hand</h3>

[Website and simulator](https://atacanymc.com.tr/ToneProject/) &nbsp;|&nbsp; [Documentation](docs/index.md) &nbsp;|&nbsp; [Build one](#quick-start) &nbsp;|&nbsp; [Technical drawing](assets/pdf/tone-technical-design.pdf)

[![CI](https://github.com/AtaCanYmc/ToneProject/actions/workflows/ci.yml/badge.svg)](https://github.com/AtaCanYmc/ToneProject/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-2b2b2b.svg)](LICENSE)

</div>

Tone is an ESP32 device and a small Python client. Turn the saddle to set a level. Press it to switch between volume, bass and treble. A ring of LEDs shows the level in the color of the active mode, and the client applies volume changes to macOS or Windows over Bluetooth Low Energy.

[Sezin Sözden](https://www.ffadgrad.ieu.edu.tr/id-projects/sezin-sozden) designed Tone as an industrial design graduation project at İzmir University of Economics. [Ata Can Yaymacı](https://github.com/AtaCanYmc) wrote the firmware and the desktop client.

## Contents

- [Project status](#project-status)
- [How it works](#how-it-works)
- [Quick start](#quick-start)
- [Wiring](#wiring)
- [Repository layout](#repository-layout)
- [Documentation](#documentation)
- [Contributing](#contributing)
- [Credits](#credits)
- [License](#license)

## Project status

Tone is a working prototype. The design documents describe the complete product, and the code covers part of it.

| Capability | State |
| :--- | :--- |
| Turn to set a level, press to change mode | Works |
| LED ring shows level and mode color | Works |
| Volume control on macOS and Windows | Works |
| Bass and treble | Sent by the device and logged by the client. Not applied to the audio output. |
| Ring starts at the computer's current volume | The client sends the value. The firmware does not read it yet. |
| Reconnect after a dropped connection | Not implemented. Reset the board, then restart the client. |
| Power button, battery, mobile app, custom colors | Design only |

## How it works

![Joystick input goes to ToneOS on the ESP32, which lights the LED ring and notifies ToneTerminal over Bluetooth Low Energy. ToneTerminal sets the system volume on macOS or Windows.](assets/diagrams/system-architecture.svg)

| Mode | LED color | Range | Effect on the computer |
| :--- | :--- | :---: | :--- |
| Volume | White, `rgb(255, 255, 180)` | 0 to 100 | Sets the system output volume |
| Bass | Purple, `rgb(138, 43, 226)` | 0 to 100 | Logged only |
| Treble | Orange, `rgb(255, 130, 20)` | 0 to 100 | Logged only |

## Quick start

You need an ESP32 DevKit or ESP32-C3 board, a two-axis analog joystick with a push switch, a WS2812B LED ring, [PlatformIO](https://platformio.org/) and Python 3.10 or newer.

**1. Flash the firmware.** Wire the parts as shown in [Wiring](#wiring), connect the board over USB, then run the command for your board from the repository root:

```bash
make firmware-upload      # ESP32 DevKit (WROOM-32)
make firmware-upload-c3   # ESP32-C3
```

Leave the joystick centered while the board starts. ToneOS uses that position as the origin.

**2. Start the desktop client.**

```bash
cd libs/ToneTerminal
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python3 main.py
```

The client scans for `Tone Equalizer`, connects, and logs each change. macOS asks for Bluetooth permission the first time.

Run `make help` to list every build, test and documentation command.

## Wiring

| Signal | ESP32 DevKit (default) | ESP32-C3 | Connects to |
| :--- | :---: | :---: | :--- |
| Joystick X | `GPIO 34` | `GPIO 3` | X potentiometer |
| Joystick Y | `GPIO 35` | `GPIO 4` | Y potentiometer |
| Press switch | `GPIO 25` | `GPIO 5` | Joystick switch, active low |
| LED data | `GPIO 13` | `GPIO 10` | WS2812B `DIN` |
| LED count | 13 | 11 | Set by `NUMPIXELS` |

The pins are defined at the top of [`main.cpp`](libs/ToneOS/src/main.cpp). ESP32 inputs are not 5 V tolerant, so power the joystick from 3.3 V.

## Repository layout

```text
ToneProject/
├── libs/
│   ├── ToneOS/          ESP32 firmware in C++ (PlatformIO)
│   └── ToneTerminal/    Desktop client in Python, with unit tests
├── docs/                Guides in Markdown, also published on the website
├── site/                Website source and build script
├── assets/              Renders, diagrams, logo and design PDFs
└── Makefile             Build, test and preview commands
```

## Documentation

| Guide | Read it to |
| :--- | :--- |
| [User manual](docs/user-manual.md) | Set up, use, clean and troubleshoot Tone |
| [Interaction and modes](docs/interaction-and-modes.md) | See how movement becomes a level and a light |
| [Hardware](docs/hardware-architecture.md) | Check dimensions, parts and pin assignments |
| [Bluetooth protocol](docs/bluetooth-protocol.md) | Write another client for the device |
| [Design](docs/design-philosophy.md) | Learn why Tone looks and behaves as it does |

## Contributing

[CONTRIBUTING.md](CONTRIBUTING.md) covers the development setup, checks and commit format. The unfinished rows in [Project status](#project-status) are good places to start.

## Credits

**Industrial design, product concept and renders:** Sezin Sözden ([email](mailto:sezinsozden@gmail.com), [portfolio](https://sezinsozden.my.canva.site/portfolio), [graduation catalog](https://www.ffadgrad.ieu.edu.tr/id-projects/sezin-sozden)). Graduation project, 2025, Department of Industrial Design, Faculty of Fine Arts and Design, İzmir University of Economics. Advisors: Asst. Prof. Can Özcan, Lect. Özgür Deniz Çetin and Res. Asst. Anıl Dinç Demirbilek.

**Firmware and software:** Ata Can Yaymacı ([GitHub](https://github.com/AtaCanYmc), [email](mailto:atacanymc@gmail.com)).

## License

The source code is available under the [MIT License](LICENSE). The industrial design, renders and PDFs in `assets/` are Sezin Sözden's work. Contact the designer before reusing them.
