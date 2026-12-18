# Build and validation notes

## What is documented

The bench video shows a physical assembly with an upper cap, exposed coils, and a finger pressing the cap. The video does not show the electrical output of the press detector or a measured force or travel.

## System diagram

```mermaid
flowchart LR
    A[Floating cap and magnet] --> B[Hall position sensing]
    B --> C[Levitation feedback]
    C --> D[H-bridge and coil]
    D --> A
    B --> E[Press detection]
    E --> F[Switch output]
    G[Thermal cutoff] --> D
```

This is a functional diagram redrawn from the reference schematic, not a substitute for the original electrical drawing. The reference drawing credits **lililil**; see the [English schematic PDF](magnetic-levitation-schematic-english.pdf).

## Reproduction checklist

1. Record the cap, coil assembly, and sensor positions. Photograph or sketch the mounting geometry before changing it.
2. Confirm that the cap can settle at rest. Note any visible oscillation or contact with the base.
3. Observe cap motion under repeated presses and on release. The demo is a qualitative record, not a measurement.
4. Log the Hall sensor signal at rest and during stable presses. Save the result as a CSV with `state,value` columns, using states `rest` and `pressed`.
5. Check whether the two measured ranges separate using `python3 analyze_button_press_threshold.py measurements.csv`. Check switching output on separate trials before treating the result as a validated button.

## Results status

Only the visual demonstration is recorded here. No measured threshold, switching latency, repeatability, or thermal results are available. The analyzer is a newly added bench utility, not original controller code or firmware.
