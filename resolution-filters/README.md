# Resolution filter board: checking a Rev 1 board

This covers boards marked **"Resolution Filter Rev 1"** on the back.

The board has no wiring faults. All of its connections match the Kanga schematic, so there is nothing to cut or jumper. The problems are in the parts lists: the spreadsheets in `resolution-filters/` give wrong values for two groups of parts.

## Summary

| # | Parts | Check for | Why |
|---|---|---|---|
| 1 | Y501 to Y504 | ECS-10.7-**15B**, two sets | The parts lists say 7.5B, which does not suit this circuit |
| 2 | C504, C513 | 100 pF | The parts lists say 120 pF |
| 2 | C507, C510 | 150 pF | The parts lists say 180 pF |
| 3 | R501, R502, R503 | Heat damage | A Rev 2 2nd mixer can put DC into this board |
| 4 | K501, K502 | 12 V coil, G5V-1 DC12 | A 5 V relay would overload R504 and R505 |

![Parts to check on the Rev 1 board](rev1-check.png)

**Do not order from the spreadsheets.** They also use older reference numbers that do not match this board. For example, their C512 is this board's C507. Use the schematic.

## Details

### 1. Crystal filters

| Part | Bandwidth | Designed for |
|---|---|---|
| ECS-10.7-7.5B | 7.5 kHz | 1.8 kΩ |
| ECS-10.7-15B | 15 kHz | 3 kΩ |

T501, T502 and the R509 to R511 pad are all 3 kΩ. With 7.5B filters the passband is narrower and uneven.

- The 15B is sold as a set of two cans. The board needs two sets.
- Keep each set together: one in Y501 and Y502, the other in Y503 and Y504.
- The dot on each can goes toward the dot printed on the board, at the edge.

### 2. LC filter capacitors

120 pF and 180 pF are the values in the original 10.0 MHz circuit. This analyzer's IF is 10.7 MHz.

| C507 and C510 | Highest frequency the middle sections reach | Result at 10.7 MHz |
|---|---|---|
| 150 pF | 11.3 MHz | Peaks with the trimmers near the middle |
| 180 pF | 10.5 MHz | Cannot be peaked. About 9 dB low |

### 3. DC from the 2nd mixer

This board has no DC blocking at its input. A Rev 2 2nd mixer board without its added output capacitor puts DC on it and overloads these ¼ W parts: about 1.6 W in R501 with the crystal filter selected, and about 0.75 W in R502 with the LC filter selected.

Make the output capacitor fix in [the 2nd mixer README](../2ndmixer-2ndlo/README.md) before connecting the boards. If they have already been run together, measure R501 (36 Ω), R502 (150 Ω) and R503 (150 Ω), and replace any that are discolored.

## Assembly notes

- **T501, T502:** 39 turns of #30 on an FT50-61 core go in the "Large Winding" holes. The 5-turn link of #24 goes in the "Small Winding" holes, nearest the relays.
- **L501 to L504:** 17 turns of #22 on a T50-6 core.
- **R507** is a wire jumper. **R506 and R508** can be left out, as Kanga does.
- **D501, D502:** the band goes toward the "K" mark. The two diodes face opposite ways.
- **+15 V terminal:** the screw nearer the "+15" label is positive. The other is ground.
- **"+15" at TP502 and TP503** marks the relay coils, which run at about 11.7 V.
- **"In" and "Out":** the square pad is the coax center conductor.

## Checks

Power off:

| Measure | Expect |
|---|---|
| +15 to ground | Not a short |
| "In" center to ground | About 83 Ω |

Power on, with +15 V at J503:

| Measure | Expect |
|---|---|
| TP502 and TP503 | About 11.7 V |
| Supply current | About 25 mA |
| "In" center to ground, 2nd mixer disconnected | 0 V |

+15 V at J503 selects the crystal filter (30 kHz position). With no supply, the LC filter (300 kHz position) is selected.

## Tune and test

Use a 10.7 MHz signal, 50 Ω in and out.

1. **LC filter:** with +15 V off, peak C503, C506, C509 and C512 at 10.7 MHz. Repeat until there is no improvement.
2. **Crystal filter:** with +15 V on, peak C518 to C523 at 10.7 MHz, then sweep 10.68 to 10.72 MHz in steps of 1 kHz or less and adjust for a flat top.

| Filter | Loss at 10.7 MHz | 3 dB bandwidth |
|---|---|---|
| LC | About 9 dB | About 340 kHz |
| Crystal | About 20 dB | About 12 kHz |

The 36 Ω and 150 Ω input pad accounts for about 6 dB of both. The pad in the middle of the crystal filter adds another 6 dB. These figures are simulated, and the crystal figures come from an approximate model.

## If the board is marked Rev O

An earlier design is marked "Rev O". It has two faults, and its reference numbers are different:

- **Crystal filter pins:** the output and ground pins are swapped on all four crystal filters, so the crystal filter does not work.
- **"+15" label:** it is printed next to the ground screw of the +15 V terminal.

Its LC filter is wired correctly. Replacing it with a Rev 1 or later board is easier than reworking the crystal filter pins.

## Rev 2

Rev 2 of the design files (2026-12-29) has the same circuit and part positions as Rev 1. A Rev 1 board with the right parts does not need replacing. Changes:

- the crystal filters and relays named by their full part numbers
- two ground vias added to tie down small pieces of ground copper
- larger silkscreen text and corrected footprint outlines
- a working simulation

There are no Gerbers in the project. Generate them before ordering Rev 2.

[SIMULATION.md](SIMULATION.md) describes the simulation. The figures here are calculated or simulated. They have not been measured on a board.
