# IF and log amp board: building and correcting a Rev 1 board

This covers boards marked **"IF Log Amp Rev 1"** on the silkscreen (Gerbers dated 2024-03-10).

The board has no wiring faults. All of its connections match the Kanga schematic, and nothing needs to be cut. There is one capacitor to add, one coil to wind correctly, and some labels that are misleading.

## Summary

| # | Part | Problem | Fix |
|---|---|---|---|
| 1 | U304 (LM317L) | No bypass capacitor at its input | Add 0.1 µF from pin 3 to ground |
| 2 | L301, C313 | At the 1.05 µH on our schematic, the filter cannot tune to 10.7 MHz | Wind L301 with 15 turns, about 0.9 µH |
| 3 | Test points | Four labels are misleading | See "Labels" |

![Rework points on the Rev 1 board](rev1-rework.png)

## Fixes

### 1. Add a capacitor at U304

W7ZOI's drawing has a 0.1 µF capacitor at the LM317L input. Kanga's drawing leaves it out, so the board has no place for it.

On the **underside** of the board, solder a 0.1 µF, 50 V ceramic capacitor between:

- U304 pin 3, the round pad farthest from the square one
- the R307 pad nearest U304, which is ground

The two pads are about 5 mm apart. Keep the leads short and insulate them.

### 2. Wind L301 for 10.7 MHz

This analyzer's IF is 10.7 MHz. W7ZOI's circuit used 1.05 µH at 10.0 MHz, and he notes that it needs changes for 10.7 MHz.

Wind **15 turns of #22 wire on a T50-6 core**, as Kanga does. That is about 0.9 µH.

| L301 | Lowest-capacitance end of C313 tunes to | Result |
|---|---|---|
| 0.9 µH | above 10.7 MHz | Peaks with C313 near 16 pF |
| 0.95 µH | about 10.65 MHz | Just misses |
| 1.05 µH | about 10.1 MHz | About 15 dB low at 10.7 MHz |

These figures are simulated, with no stray capacitance. Strays make a high inductance worse. If C313 peaks only at its minimum setting, spread the turns apart or remove one.

## Labels

| Marking | What it is |
|---|---|
| 603 Pin 8 | The +10 V supply, before R318. It is not U301 pin 8 itself |
| 803 In, 803 Out, 803 +5 | Input, output and supply of U302, the **AD8307** |
| `**` beside U301, U302 and U303 | Pin 1 |

## Assembly notes

- **T301:** the 8-turn winding goes in the two holes nearer the "IF Gain" edge. The 2-turn winding goes in the other two. The direction of the windings does not matter.
- **IF gain pot (10 kΩ):** the square pad goes to the high-gain end, the middle pad to the wiper and the last pad to the low-gain end. Do not ground any of the three wires.
- **"In" and "Out":** the square pad is the coax center conductor.
- **+15 V terminal:** the screw nearer the "+15" label is positive. The other is ground.
- **C305 and C311:** the positive lead goes in the square pad.

## Checks with power off

1. "+15" to ground: not a short.
2. "603 Pin 8" to ground: not a short.
3. D301 band toward the "K" mark.

## Checks with power on

Use a supply limited to about 100 mA, with no signal connected. Expect the board to draw about 50 mA.

| Point | Expected DC |
|---|---|
| 603 Pin 8 (+10 V supply) | 10.3 V |
| 803 +5 | 4.9 V |
| 603 Pin 4 | 5.2 V |
| U301 pin 2 | 5.8 V |
| U301 pin 1 | Moves between about 4.8 V and 7.0 V with the gain pot |
| Q301 emitter | 1.7 V |
| CA3140 Out | 4.2 times the voltage at "803 Out" |

Allow about 10%.

## Tune and test

1. Connect a 10.7 MHz signal at about -50 dBm to "In". Set the IF gain to the middle.
2. Measure DC at "CA3140 Out". Adjust C313 for the highest reading.
3. Change the input level in 10 dB steps. "803 Out" should change by about 0.25 V per step and "CA3140 Out" by about 1.05 V.

Kanga gives about 0.25 V at the AD8307 output for -70 dBm at its input, and 2.3 V for +10 dBm.

## Rev 3

Rev 3 of the design files (2026-12-28) includes:

- C315, the 0.1 µF capacitor at U304
- L301 and C313 values corrected on the schematic
- corrected test point labels
- ground copper and tracks kept 0.5 mm from the board edge

There is no Rev 2 board. The schematic was already marked 2.0 when the Rev 1 boards were ordered.

The files in `if-and-log-amp/gerbers/` are still the Rev 1 set. Generate new ones before ordering Rev 3. The parts lists and `bom/ibom.html` also predate C315.

[SIMULATION.md](SIMULATION.md) describes the simulation. The voltages, levels and tuning figures here are calculated or simulated. They have not been measured on a board.
