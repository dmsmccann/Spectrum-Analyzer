# 2nd mixer and 2nd LO board: correcting a Rev 2 board

This covers boards marked **"2nd Mixer 2nd Local Osc. Rev 2"** on the silkscreen.

> **Do not connect power until fixes 1 and 2 are done.**
>
> - Q202 is specified as a 2N5179, which is overloaded in this circuit.
> - The output has DC on it. It can overheat resistors on this board and on the resolution filter board.

The board's connections match the Kanga schematic. These two faults are in the Kanga schematic itself, and the original QST article (August 1998, Figure 7) has neither.

## Summary

| # | Part | Problem | Fix |
|---|---|---|---|
| 1 | Q202 | 2N5179 runs at about 3 times its power rating | Fit a 2N5109 with a heat sink |
| 2 | Output (J204) | No DC blocking capacitor | Add 0.1 µF in series with the output |
| 3 | L201 | Top pad is 0.27 mm from the board edge, at about +14 V | Keep it clear of the enclosure |
| 4 | R206, R207, R208 | LO drive to the mixer may be low | Measure it, then adjust the pad |

![Rework points on the Rev 2 board](rev2-rework.png)

## Fixes

### 1. Replace Q202 with a 2N5109

| | In this circuit | 2N5179 limit | 2N5109 limit |
|---|---|---|---|
| Collector current | 47 mA | 50 mA | 400 mA |
| Collector to emitter | 12.3 V | 12 V | 20 V |
| Power, no heat sink | 0.58 W | 0.2 W | 1 W |

QST also lists the 2N3866 and 2SC1252. Check their lead order before using one.

1. Remove the 2N5179.
2. Bend the 2N5109's leads inward to fit the smaller hole pattern. Seen from the top, emitter goes in the **right** hole (square pad), base in the **top** hole and collector in the **left** hole.
3. Leave the **bottom** hole empty. It is ground.
4. Mount the transistor about 3 mm above the board. Its metal case is normally connected to the collector, so it must not touch the ground pad under it, the enclosure or any other part. Confirm this with an ohmmeter.
5. Fit a clip-on TO-39 heat sink. It will also be at about +13 V.

Q201 is also a 2N5179. It is correct and runs well within its ratings.

### 2. Add a DC blocking capacitor to the output

The "Out" pad is connected through T201 to Q202's supply, at about +13.6 V. The resolution filter board has a 36 Ω and 150 Ω input pad with no capacitor in front of it. With the two boards connected:

| Filter selected | R217 (27 Ω, ¼ W) | R1219 (36 Ω, ¼ W) | R1218 (150 Ω, ¼ W) |
|---|---|---|---|
| 300 kHz | 0.7 W | 0.1 W | 0.75 W |
| 30 kHz | 2.1 W | 1.6 W | 0.4 W |

1. Disconnect the coax center conductor from the square "Out" pad.
2. Connect a 0.1 µF, 50 V ceramic capacitor between that pad and the coax center conductor. Keep the leads short.
3. Insulate the joint. The shield stays on the round pad.

If the two boards have ever been powered while connected, check R217 on this board, and R1218, R1219 and R1220 on the resolution filter board. Replace any that are discolored or out of tolerance.

### 3. Keep L201 away from the board edge

Its top pad is at about +14 V. Trim the lead and solder close to the board, and check that nothing touches the enclosure or a metal standoff. The ground copper also runs right to the edge on all sides.

### 4. Set the LO level

The mixer needs about **+17 dBm** of LO. The simulation predicts only about +11 dBm with the values as drawn, so measure it. See "Set the oscillator and LO level" below.

## Labels

| Marking | Meaning |
|---|---|
| TP209 "TUF-Out" | IF output of the mixer. The mixer is an ADE-1H, not a TUF-1H |
| TP211 "Q-Coll", TP212 "Q-Emit" | Collector and emitter of Q202 |
| `**` beside U201 | Output pin of the MAV-11. The dot on the part goes on this side |

## Builder's notes on the schematic

The schematic has two notes, "used 3T" beside L201 and "changed to 5.6pf" beside C205. It is not known whether the built board has these changes. Check it:

- **L201 with 3 turns** instead of 4 has about 25 nH instead of 40 nH. It then needs more capacitance than the trimmer is likely to provide, and the oscillator may not start.
- **C205 at 5.6 pF** instead of 15 pF lowers the LO level by about 6 dB in the simulation.

## Checks with power off

1. "+15" to ground: not a short.
2. Q202 case to ground: open.
3. "Out" coax center to the "Out" pad: open. The new capacitor blocks DC.
4. L201 to ground: not a short.
5. The dot on U201 is on the `**` side.

## Checks with power on

Use a supply limited to about 200 mA. Leave the output coax disconnected from the next board. The board should draw about 125 mA.

| Point | Expected DC |
|---|---|
| TP201 (Q201 base) | 5.2 V |
| TP204 (Q201 emitter) | 4.5 V |
| TP208 (MAV-11 output) | 5.5 V |
| TP210 (Q202 base) | 2.1 V |
| TP212 (Q202 emitter) | 1.3 V |
| TP211 (Q202 collector) | 13.6 V |
| Output coax center | 0 V |

Allow about 10%. RF on TP201 and TP204 can upset a meter, so use a 10 kΩ resistor in series with the probe tip there. Turn the power off if Q202 is too hot to touch or TP212 is above 1.6 V.

## Set the oscillator and LO level

1. Turn the power off. Remove the crystal Y201 and temporarily fit a 51 Ω resistor in its place.
2. Open jumper JP201. Connect a 50 Ω power meter, or a scope with a 50 Ω load, to the JP201 pad nearer R212 and to ground.
3. Turn the power on. Adjust C299 until the oscillator runs at 100 MHz.
4. Turn the power off, refit the crystal and turn the power on again. The frequency should be very close to 100 MHz. If it does not start, move C299 slightly.
5. Read the LO level. The target is +17 dBm, which is 2.24 V RMS or 6.3 V peak to peak across 50 Ω.
6. If it is low, reduce the pad:

| Pad | R206 and R208 | R207 | Simulated LO |
|---|---|---|---|
| 6 dB (as drawn) | 150 Ω | 36 Ω | +11 dBm |
| 3 dB | 300 Ω | 18 Ω | +14 dBm |
| None | Leave out | Wire link | +16 dBm |

7. Refit JP201.

## Final check

Apply -35 dBm at 110.7 MHz to the input. QST says this should give a reference-level response on the finished analyzer. Kanga gives the board's gain at 10.7 MHz as about 9 dB. The simulation predicts about 15 dB with a 2N5109.

## Rev 3

Rev 3 of the design files (2026-12-26) includes:

- 2N5109 for Q202, with a TO-39 footprint
- C215, the 0.1 µF output capacitor
- L201 moved 1 mm away from the edge, and ground copper kept 0.5 mm from the edge
- ground vias at U201 and U202 and across the board
- corrected test point labels

The pad values are not changed, because the right ones depend on your measurement. [SIMULATION.md](SIMULATION.md) describes the simulation.

The voltages, power and levels here are calculated. They have not been measured on a board.
