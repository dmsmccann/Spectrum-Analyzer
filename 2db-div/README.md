# 2 dB per division board: correcting a Rev 0 board

This covers boards marked **"2db/Div Rev 0"** on the front.

The amplifier is wired correctly except for one capacitor. The board also has no pads for the two switches, the video capacitors or the oscilloscope output, so those must be wired off the board.

## Summary

| # | Fix | Why |
|---|---|---|
| 1 | Move the C1001 + lead to R1001 | It filters the wrong side of R1001 |
| 2 | Wire the scale switch, video switch and two capacitors | The board has no pads for them |
| 3 | Check R1004, R1007 and R1009 | The parts list gives 5% parts. They set the gain |

![Corrections on the Rev 0 board](rev0-fixes.png)

## 1. Move C1001

C1001 should filter the op amp's supply after R1001. On Rev 0 it is across the +15 V input instead, so noise on +15 V reaches the op amp and the offset adjustment.

1. Lift the **+** lead of C1001 (A). Leave the other lead in place.
2. Join the lifted lead to the top lead of R1001 (B). This is the end of R1001 farther from C1001.
3. Insulate the jumper.

C1002 is correct.

## 2. Wire the switches

| Switch | Type | Common | One side | Other side |
|---|---|---|---|---|
| SW1001, scale | SPDT | Scope Y | 2 dB: top hole of R1013 (C) | 10 dB: J1002 (D) |
| SW1002, video filter | SPDT, center off | Scope Y | C1003, 0.1 µF to ground | C1004, 3.3 µF to ground |

- "Scope Y" is the center conductor of the oscilloscope connector. Ground its shell to the board.
- The top hole of R1013 is the end farther from TP1002.
- The log gain control, R2, is a separate 10 kΩ pot off the board. Its top goes to the IF and log amp output, its wiper to J1002, and its bottom to ground. Fit only one.

## 3. Parts list

Check these before ordering from `2db-div/2db-div.xlsx`:

| Part | Listed | Use |
|---|---|---|
| R1004, R1009 (20 kΩ), R1007 (10 kΩ) | 5% | 1% |
| J1001, J1003 | Würth 691137710002, 5 mm pitch | Würth 691103110002, 3.5 mm pitch |
| C1001, C1002 | Quantity 1 | Quantity 2 |

The gain should be 5. With 5% parts it could be anywhere from about 4.4 to 5.8, and the scale would not be 2 dB per division.

## Checks

Power off:

| Measure | Expect |
|---|---|
| +15 to ground, -15 to ground | Not a short |
| C1001 + lead to U1001 pin 8 | 0 Ω |
| C1001 + lead to +15 terminal | About 43 Ω |

The +15 and -15 labels are correct. Each is next to its own screw, and the other screw of each terminal is ground.

Power on, with J1002 disconnected from R2 and joined to ground:

| Measure | Expect |
|---|---|
| U1001 pin 8 | Slightly below +15 V |
| U1001 pin 4 | Slightly above -15 V |
| TP1001 | About 0 V |
| TP1002 | About -0.6 V (held there by D1001) |

Then put +1 V on J1002. TP1001 should read about -2 V.

## Calibrate

This is Hayward's procedure. His R1 is R1006 (coarse offset) and his R2 is R1012 (fine offset). Set the oscilloscope to 0.5 V per division.

1. Switch to 10 dB. Apply -30 dBm to the analyzer input.
2. Adjust the IF gain to put the signal at the top of the screen. Then adjust log gain and IF gain together until a step attenuator gives 10 dB per division.
3. With the signal at the top of the screen, switch to 2 dB. Adjust R1006, then R1012, to bring the signal back on screen.
4. Reduce the signal in 1 dB steps. Each step should move it half a division.

To look at weak signals, set the level at 10 dB, switch to 2 dB and adjust R1006 and R1012 again.

## Rev 2

Rev 2 of the design files (2026-12-29) makes these corrections on the board:

- C1001 is on the op amp side of R1001
- C1003 and C1004 are on the board
- there are labeled pads for both switches and the oscilloscope output
- there is a working simulation

A corrected Rev 0 board does not need replacing. There are no Gerbers in the project. Generate them before ordering Rev 2.

[SIMULATION.md](SIMULATION.md) describes the simulation. The circuit was compared with Hayward's drawing, because Kanga has none for this board. The figures here are calculated or simulated. They have not been measured on a board.
