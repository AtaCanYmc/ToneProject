# Interaction and modes

Tone has two gestures. Turn the saddle to set a level. Press it to change what the level controls.

![A hand presses the saddle. Three LED rings show treble in orange, bass in purple and volume in white.](../assets/renders/tone-modes-press.jpg)

## Gestures

| Gesture | Result |
| :--- | :--- |
| Lean the saddle and move it around the ring | Sets the active mode from 0 to 100 |
| Press the saddle | Moves to the next mode: volume, bass, treble, then volume again |
| Release the saddle | Keeps the last level |

The product design also has a power button on the base. The current firmware does not support it.

## Modes

| Index | Mode | LED color in firmware | Level range |
| :---: | :--- | :--- | :---: |
| 0 | Volume | `rgb(255, 255, 180)` white | 0 to 100 |
| 1 | Bass | `rgb(138, 43, 226)` purple | 0 to 100 |
| 2 | Treble | `rgb(255, 130, 20)` orange | 0 to 100 |

Each mode keeps its own level until the board restarts. Change names, ranges and colors with the `setMode` calls in [`main.cpp`](../libs/ToneOS/src/main.cpp).

Only volume changes the sound today. [Bluetooth protocol](bluetooth-protocol.md#how-the-client-applies-volume) explains what happens to bass and treble.

## From movement to level

![A hand turns the saddle. The ring beside it is lit from 0 to a little over halfway.](../assets/renders/tone-slide-rotate.jpg)

The saddle sits on a two-axis joystick, so the level depends on the direction you lean it. It is an absolute position, not a count of turns.

1. At startup, ToneOS records the resting position of both axes as the origin.
2. Every 100 ms it reads both axes and subtracts the origin. The ADC range is 0 to 4095.
3. An axis within 450 counts of the origin reads as zero. If both are zero, the level does not change.
4. `atan2(y, x)` gives the angle, with a 90 degree offset to place zero.
5. Angles from 0 to 330 degrees map to 0 to 100, rounded up. The last 30 degrees do nothing, which keeps the level from jumping between 100 and 0.
6. If the level changed, ToneOS updates the ring and sends a notification.

## From level to light

The number of lit LEDs is:

```text
lit = ceil(level / 100 × (LED count + 1))
```

With the DevKit's 13 LEDs, level 50 lights 7 and any level above 85 lights the whole ring. The ESP32-C3 build uses 11 LEDs.

Changing mode flashes the whole ring in the new color for one second, then shows that mode's level. ToneOS does not read input during the flash.

> [!NOTE]
> `setMode` accepts a brightness value, and `main.cpp` passes 150. ToneOS stores it without applying it, so the ring runs at full brightness. Allow for that when you choose a power supply.
