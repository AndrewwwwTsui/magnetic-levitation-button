# Magnetic Levitation Button

Can a button float at rest and still register a press? This project explores a contactless input that uses magnetic levitation instead of a conventional mechanical switch.

## How the reference circuit is organized

- **Position sensing:** A Hall sensor reads the magnetic field associated with the floating element.
- **Levitation control:** A feedback loop uses that signal to adjust a coil through an H-bridge.
- **Press detection:** A separate sensing circuit looks for the floating element to move past a threshold, so the button can register intentional travel.
- **Thermal protection:** The reference schematic includes a normally closed thermal cutoff.

The challenge is setting the press threshold so that normal levitation movement does not count as a press. A useful next validation would be to log the sensor output at rest and during repeated presses to see whether those ranges overlap.

## Scope

These are project notes based on a reference schematic. This page does not claim original ownership of the circuit, a tested prototype, or measured performance. The original schematic is not redistributed here because its author and redistribution terms have not been verified.
