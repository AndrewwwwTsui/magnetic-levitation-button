# Magnetic Levitation Button

Can a button float at rest and still register a press? This project explores a contactless input that uses magnetic levitation instead of a conventional mechanical switch.

## Prototype demo

[Watch the 4-second bench demo](magnetic-button-demo.mp4). The close-up shows the floating cap, the coils below it, and a finger pressing the cap. It documents the mechanical demonstration, not electrical verification of the press-detection signal or measured performance.

## How the reference circuit is organized

- **Position sensing:** A Hall sensor reads the magnetic field associated with the floating element.
- **Levitation control:** A feedback loop uses that signal to adjust a coil through an H-bridge.
- **Press detection:** A separate sensing circuit looks for the floating element to move past a threshold, so the button can register intentional travel.
- **Thermal protection:** The reference schematic includes a normally closed thermal cutoff.

The challenge is setting the press threshold so that normal levitation movement does not count as a press. A useful next validation would be to log the sensor output at rest and during repeated presses to see whether those ranges overlap.

## Scope and credit

The reference schematic is titled *下推式磁悬浮原理图* (Rev. 1.0), dated June 12, 2023, and credits **lililil** in its title block. I have not verified a redistribution license, so the schematic is not included here. This page documents the prototype demonstration and the design I studied, without claiming authorship of the reference circuit.

## Reproduction and checks

See [build and validation notes](BUILD-NOTES.md) for the functional diagram and bench checklist. The [Python threshold analyzer](analyze_press_threshold.py) checks a labeled CSV of sensor readings; it is a new test helper, not the original firmware.
