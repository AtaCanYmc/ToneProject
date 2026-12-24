# Hardware

Tone stacks a saddle-shaped control, a joystick, an LED ring and an ESP32 board inside a round base 205 mm across. This guide covers the parts, the dimensions on the technical drawing and the wiring.

## Assembly

![Layers from top to bottom: control saddle, center sphere, joystick module, upper housing with power button, light diffuser, LED ring, and base with ESP32 board and USB-C socket.](../assets/diagrams/hardware-layer-stack.svg)

The saddle is fixed to the joystick shaft through the center sphere. Leaning or turning the saddle moves both joystick axes, and pressing it closes the joystick's switch. The LED ring shines through the diffuser between the upper housing and the base.

## Wiring

The firmware selects its pins from the board you build for.

| Signal | ESP32 DevKit (WROOM-32) | ESP32-C3 | Type |
| :--- | :---: | :---: | :--- |
| Joystick X | `GPIO 34` | `GPIO 3` | Analog input, ADC1 |
| Joystick Y | `GPIO 35` | `GPIO 4` | Analog input, ADC1 |
| Press switch | `GPIO 25` | `GPIO 5` | Digital input, internal pull-up |
| LED data | `GPIO 13` | `GPIO 10` | WS2812B data, 800 kHz |
| LED count | 13 | 11 | |

To use other pins, edit the definitions in [`main.cpp`](../libs/ToneOS/src/main.cpp). Keep the joystick on ADC1 pins.

> [!WARNING]
> ESP32 inputs are not 5 V tolerant. Power the joystick from 3.3 V. Power the LED ring from 5 V and connect all grounds together.

## Dimensions

Sheet DM-495 is the reference. Sezin Sözden issued it on 23 May 2025. All values are in millimeters.

![Sheet DM-495 with top, front and side views, a perspective view and section A-A'.](../assets/tone-technical-drawing.png)

### Widths

| Feature | Size |
| :--- | ---: |
| Base, overall | 205.30 × 205 |
| Base, upper edge | 174 |
| Upper housing, top view | 176.50 |
| Upper housing, side view | 168.50 |
| Saddle, longest side | 136 |
| Saddle, inner outline | 105 |
| Collar below the neck | 82 |
| Neck | 71.50 and 70 |
| Foot | 142.70 |
| Power button | 16.30 |

### Heights in the side view

| Feature | Size |
| :--- | ---: |
| Saddle | 37 |
| Neck, upper part | 16.80 |
| Neck, lower part | 11.50 |
| Upper housing | 19.30 |
| Base | 20 |
| Step below the base | 2.40 |
| Foot | 11 |

The saddle wall is 3.5 mm thick.

The drawing does not give an overall height. Measured against its 205 mm base, the side view is about 128 mm tall. Check the CAD model before you design packaging or a fixture around that number.

## Product specification

These values come from the designer's [user manual](../assets/pdf/tone-user-manual.pdf) and describe the intended product.

| Item | Specification |
| :--- | :--- |
| Power | 5 V, 2 A through USB-C |
| Connection | Bluetooth 5.1, USB |
| Material | Aluminum with a polished finish |
| Weight | 320 g |
| Lighting | RGB, 16 million colors |

The Bluetooth version of a prototype depends on its chip. The original ESP32 supports Bluetooth 4.2, and the ESP32-C3 supports Bluetooth 5 (LE). ToneOS only uses features that both share.
