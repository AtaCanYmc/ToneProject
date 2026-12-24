# User manual

This manual covers the current prototype: a board running ToneOS and a computer running ToneTerminal. The designer's [product manual](../assets/pdf/tone-user-manual.pdf) describes the finished product, including features that are not built yet.

## Set up

1. Flash ToneOS to the board. See the [ToneOS README](../libs/ToneOS/README.md).
2. Connect Tone to USB power. Do not touch the saddle for the first second, because Tone is recording its center position.
3. Wait for the ring to flash white. Tone is ready in volume mode, at level 0.
4. Turn on Bluetooth on the computer. You do not need to pair Tone in the system settings.
5. Install and start ToneTerminal. See the [ToneTerminal README](../libs/ToneTerminal/README.md).
6. Wait for `Connected to Tone Equalizer` in the terminal.

The ring then shows the computer's current volume. The volume stays as it is until you first turn the saddle.

> [!WARNING]
> The level follows the direction of the saddle, so one movement can jump to a high volume. Take headphones off, or start with a gentle movement near zero, until you know the positions.

## Use

- **Set a level.** Lean the saddle and move it around the ring. More lit LEDs mean a higher level.
- **Change mode.** Press the saddle and release it. The ring flashes in the color of the new mode: white for volume, purple for bass, orange for treble.
- **Stop.** Press `Ctrl+C` in the terminal, then disconnect Tone from power.

Bass and treble levels appear on the ring and in the terminal. They do not change the sound yet.

## Clean

1. Disconnect the power.
2. Wipe the saddle, housing and LED ring with a dry microfiber cloth.

Do not use alcohol, bleach, abrasive cleaners or a wet cloth. Keep Tone away from liquids, direct sunlight and heat.

## Troubleshoot

| Problem | What to do |
| :--- | :--- |
| ToneTerminal never finds the device | Reset the board. Close any other client that is connected to it. On macOS, allow your terminal application under System Settings, Privacy & Security, Bluetooth. |
| The connection drops | Wait. ToneTerminal scans and connects again by itself. If it does not find the device, reset the board. |
| The level drifts or changes without a touch | Reset the board with the saddle centered and untouched. |
| The ring stays dark | At level 0 no LEDs are lit, so turn the saddle first. If it is still dark, check the 5 V supply, ground and LED data pin. |
| Turning works but the volume does not change | Press until the ring flashes white. The device may be in bass or treble mode. |
| The volume does not change on Windows | Check that a default playback device is active, then restart ToneTerminal. |
| Volume control does nothing on Linux | ToneTerminal only sets volume on macOS and Windows. |
