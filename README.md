# Magnetic Levitation Button

Can a button float at rest and still register a press? This project explores a contactless input that uses magnetic levitation instead of a conventional mechanical switch.

## Prototype demo

[Watch the 4-second bench demo](magnetic-levitation-button-demo.mp4). The close-up shows the floating cap, the coils below it, and a finger pressing the cap. It documents the mechanical demonstration, not electrical verification of the press-detection signal or measured performance.

## How the reference circuit is organized

- **Position sensing:** Hall sensors read the magnetic field associated with the floating element.
- **Levitation control:** Feedback adjusts the coils through H-bridge drivers.
- **Press detection:** A separate comparator circuit detects movement past a threshold.
- **Thermal protection:** The reference schematic includes a normally closed thermal switch labeled 65 °C.

The challenge is setting the press threshold so that normal levitation movement does not count as a press. A useful next validation would be to log the sensor output at rest and during repeated presses to see whether those ranges overlap.

## References and credit

- **Reference circuit:** *Bottom-Push Magnetic Levitation Schematic* (Rev. 1.0, June 12, 2023), credited to **lililil** in the title block. See the [English schematic PDF](magnetic-levitation-schematic-english.pdf), with the original attribution preserved.
- **Video and build references:** Black Fruit Studio (黑果工作室) published a [levitation principles video](https://www.bilibili.com/video/BV1U94y1F7v3/?share_source=copy_web&vd_source=3caee53921c1f0944496bd5419044d2f) and an [assembly walkthrough](https://www.bilibili.com/video/BV1S64y1K7jt/). The video description explains how to get the studio’s project materials. These links are study references and do not establish the origin or license of the exact schematic revision above.

## Reproduction and checks

See [build and validation notes](build-and-validation-guide.md) for the functional diagram and bench checklist. The [Python threshold analyzer](analyze_button_press_threshold.py) checks a labeled CSV of sensor readings; it is a separate test helper, not device firmware.
