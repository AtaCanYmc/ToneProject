# Tone documentation

These guides describe the Tone hardware, its firmware and its desktop client. Each one separates what the current prototype does from what the product design proposes.

## Start here

| Guide | Read it to |
| :--- | :--- |
| [User manual](user-manual.md) | Set up, use, clean and troubleshoot Tone |
| [Interaction and modes](interaction-and-modes.md) | See how movement becomes a level and a light |
| [Hardware](hardware-architecture.md) | Check dimensions, parts and pin assignments |
| [Bluetooth protocol](bluetooth-protocol.md) | Write another client for the device |
| [Design](design-philosophy.md) | Learn why Tone looks and behaves as it does |

Setup for each code package is in its own README: [ToneOS firmware](../libs/ToneOS/README.md) and [ToneTerminal client](../libs/ToneTerminal/README.md).

## System overview

![Joystick input goes to ToneOS on the ESP32, which lights the LED ring and notifies ToneTerminal over Bluetooth Low Energy. ToneTerminal sets the system volume on macOS or Windows.](../assets/diagrams/system-architecture.svg)

ToneOS reads the joystick, updates the LED ring and sends each new level as a Bluetooth notification. ToneTerminal receives the notification and sets the system volume. The computer keeps playing audio through its own output. No sound passes through Tone.

## Original project documents

Sezin Sözden produced these PDFs for the 2025 graduation project.

| Document | Contents | Size |
| :--- | :--- | ---: |
| [Technical drawing](../assets/pdf/tone-technical-design.pdf) | Sheet DM-495: top, front and side views, and section A-A' | 1.2 MB |
| [User manual](../assets/pdf/tone-user-manual.pdf) | The product manual as designed | 4.6 MB |
| [Exhibition board](../assets/pdf/tone-board.pdf) | One-page project summary with exploded view | 11.0 MB |
| [Booklet](../assets/pdf/tone-booklet.pdf) | Research, sketches, renders and interface | 17.9 MB |
| [Project folder](../assets/pdf/tone-project-folder.pdf) | The full record, from research to packaging | 18.6 MB |
