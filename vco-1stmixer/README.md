# VCO and 1st mixer — manufactured board checks

**[Resume the Rev. 2 bench test](measurement/README.md)** — DC bias and tuning range checked. Next, repeat the JP101 LO drive measurement with short RG-316 in place of the mini-grabbers.

Read the revision printed beside **VCO / 1st Mixer** before fitting parts. **Rev. 2 reverses the physical orientation of U104, J105 and C103 relative to Rev. 1.** Use the picture for your revision.

| PCB marking | OSH Park order | GitHub tag | PCB commit |
|---|---|---|---|
| Rev. 0 | 2022-09-01 | [1st-mixer-rev0](https://github.com/dmsmccann/Spectrum-Analyzer/tree/1st-mixer-rev0/vco-1stmixer) | `d9eb5e8` |
| Rev. 1 | 2022-12-21 | [1st-mixer-rev1](https://github.com/dmsmccann/Spectrum-Analyzer/tree/1st-mixer-rev1/vco-1stmixer) | `ecb05c5` |
| Rev. 2 | 2025-01-26 | [1st-mixer-rev2](https://github.com/dmsmccann/Spectrum-Analyzer/tree/1st-mixer-rev2/vco-1stmixer) | `a816ec5` |
| Rev. 3 | Current design | [1st-mixer-rev3](https://github.com/dmsmccann/Spectrum-Analyzer/tree/1st-mixer-rev3/vco-1stmixer) | `8b9a3b9` |

The first three tags identify the latest matching PCB edits through each order date. The January 2025 Rev. 2 is the order-date reference. May 2026 edits still carry the same revision marking. The original OSH Park files were unavailable for a fabrication comparison.

## Rev. 2 board checks

**No wiring changes identified.** All 98 connected pads on 24 nets match the January 2025 schematic and the Rev. 3 PCB by reference and pin number. Check the following on the physical board before applying power.

![Rev. 2 component side, with J101 at lower left, J105 at top and the mixer at upper right](rev2-top.png)

The picture is a KiCad render of the January 2025 PCB. Some components appear as empty footprints. With the printed board title upright, use these landmarks.

| Part | Rev. 2 orientation or check |
|---|---|
| J105, top edge | **+15 V on the right square pad**, ground on the left. Verify the ground pad against J101 ground with power disconnected. |
| C103, left edge | Positive lead on the **right**, toward U101. |
| U101, POS-200 | Pin 1 at the lower left beside the star. |
| U102 and U103, MAV-11 | Both dots face **right**, toward the printed stars. The dot marks pin 3, the biased output. U103 drives the LO and U102 drives the IF. |
| U104, TUF-1H | Pin 1 at the **top** beside the star, body to the **right** of the pin row. From top to bottom the connections are IF output path, RF input from J104, ground, and LO from JP101. |
| J103, VCO Sample | Output marked “Out”. Pin 1 on the left carries the sample via R115. Pin 2 is ground. J102 is the first IF output. |
| C111, below J105 | Three-terminal feedthrough. Check continuity between the two outer leads and verify the middle lead is grounded. An open feedthrough interrupts the U102 supply. |

Continue with the [power-off checks](#checks-with-power-off) and [bias checks](#checks-with-power-on) below. On Rev. 2 the pad marked **VCC** is TP101, **MAV-11 TUF** is TP103 and **MAV-11 POS** is TP105.

### Rev. 2 layout findings

- **Amplifier grounding.** The nearest plated ground connections are about 14–16 mm from the U102 and U103 ground pad centers. Rev. 3 places ground vias about 1 mm away. Check gain, LO drive and stability before considering any rework. The layout alone cannot establish oscillation or loss.
- **Board edge.** KiCad 10.0.9 reported two ground-zone clearance errors at the same upper-left outline arc with the saved copper fills and original project rules. Refilling the zones on a scratch copy cleared both errors. Both checks found zero unconnected pads. Inspect the upper-left edge near the mounting hole for exposed copper or contact with mounting hardware. The refill result cannot establish which fill OSH Park used.

### Comparison with Kanga and Hayward

Rev. 2 follows the signal path in Hayward and Lawson's Figure 8. The reference numbers differ across designs. Match parts by function when using the [Kanga schematic](https://kangaus.com/documentation/New%20SA/VCO_SCH.pdf), [PCB drawing](https://kangaus.com/documentation/New%20SA/VCO_PCB.pdf) or [parts list](https://kangaus.com/documentation/New%20SA/VCO_Partslist.xlsx).

| Circuit | Rev. 2 comparison |
|---|---|
| VCO tuning | R105 (1.5 kΩ) and C102 (0.1 µF) match R101 and C101 in both Figure 8 and Kanga's schematic. |
| Mixer | Rev. 2 uses the four-pin TUF-1H from Figure 8. Kanga's drawing uses a six-pin ADE-1H. Follow the Rev. 2 pin order above. The KiCad net named `U104-RF` carries the converted signal to the IF pad, as in Figure 8. |
| Pads and bias | Both 150 Ω / 36 Ω / 150 Ω pads, the 470 Ω sample resistor and the 0.3 µH chokes agree with Figure 8. Keep both 220 Ω resistors in each parallel bias pair (R107/R109 and R114/R116) to share dissipation. |
| Supply filtering | C111 feeds the IF amplifier branch through R112. Figure 8 shows a feedthrough at the common supply entry. Kanga shows a direct supply bus. Verify both amplifier bias voltages separately. |

References checked include [August 1998 QST, Figure 8, p. 42](../literature/QST_Aug_1998.pdf#page=8), [September 1998 QST](../literature/QST_Sep_1998_p37-40.pdf), [Hayward's early updates, pp. 14 and 18](../literature/Early%20SA%20Updates%2010june00.pdf#page=18) and the [October 2008 update](../literature/SA_Oct08.pdf).

## Rev. 1 board checks

This section covers the manufactured board marked **"VCO / 1st Mixer Rev. 1"** (PCB file dated 2022-12-11). No track cuts or jumpers are needed.

The faults are in the silkscreen. If you fit three of the parts the way it suggests, they go in backwards.

| # | Part | What to look for |
|---|---|---|
| 1 | U102 and U103 (MAV-11) | The printed star is at the **input**. The dot on the part marks the **output**. |
| 2 | U104 (TUF-1H) | The printed outline is on the wrong side of the pins |
| 3 | J103 (VCO Sample) | Marked "In", but it is an output |

> **Warning:** do not apply power until you have checked U102, U103 and U104. A reversed MAV-11 has its supply on the input pin and may be damaged.

![Component side of the Rev. 1 board with the correct part positions marked](rev1-check.png)

All directions are for the **component side, with the board text upright**.

### 1. U102 and U103: dot to the right

- **Correct:** the dot is on the **right**, away from the printed star. The right-hand lead is pin 3, the output.
- **Wrong:** the dot is on the left, next to the star.

The lead opposite the dot is the input, and may have a diagonal cut at its end.

If one is backwards, remove it and fit a new one if power has been applied. Otherwise you can turn the original around.

### 2. U104: body to the left

- **Correct:** pin 1 is in the **square pad**, at the bottom of the row. A blue bead around the pin, on the underside, marks it. The body extends about 4 mm to the **left** of the pins and covers little of the printed outline.
- **Wrong:** the body sits inside the printed outline. This reverses the pins, so LO and RF are swapped and the RF input is grounded.

If it is backwards, remove it, clear the holes and refit it. Use the pin order, not the outline.

### 3. J103: relabel it

Mark J103 "Out". The square pad is the signal and the round pad is ground.

### Parts that are marked correctly

- **U101 (POS-200):** the "MCL" on the case reads upright, at the upper left. The printed star at the lower left is pin 1.
- **C103:** the "+" is on the left.
- **J105:** the "+15" is on the left.

## Checks with power off

Remove the JP101 jumper and disconnect all cables.

| Measure between | Expected | If not |
|---|---|---|
| U104 metal case and ground | Near 0 Ω | U104 is probably backwards |
| U104 metal case and J104 square pad | Not a direct short | U104 is probably backwards |
| TP101 and +15 | About 150 Ω | Check R102 |
| TP105 and +15 | About 157 Ω | Check R113, R114, R116 and L102 |
| TP103 and +15 | About 165 Ω | Check R107, R109, R111, R112 and L101 |

The parts connected to ground can lower the last three readings a little. Swap the probes and use the higher one.

## Checks with power on

Verify polarity at J105 for your revision before connecting +15 V. Leave the JP101 jumper off. On this bench, check the three DC test points with the DVM and estimate branch currents from the voltage drops. Switch off if the supply voltage collapses or a part overheats.

| Point | Expected |
|---|---|
| Supply current | About 140 mA |
| TP101 (POS-200 supply) | About 12 V |
| TP103 and TP105 (MAV-11 outputs) | About 5.5 V each |

A MAV-11 output that is far from 5.5 V suggests that the part is reversed, damaged or oscillating.

**LO level.** With the jumper off, measure from the square JP101 pin to ground through a suitable attenuator into 50 Ω. The original QST article calls for **+16 to +18 dBm**. Verify the test lead, attenuation and amplifier gain before considering changes to R106, R108 and R110. Power down and remove the test cable before refitting the jumper.

## Rev. 1 grounding

The board has no ground vias near the MAV-11s, so their ground leads are 8 to 17 mm from the nearest plated ground hole. If an amplifier is unstable or its gain is low, drill a small hole beside each ground lead, clear of the tracks on both sides, and solder a short wire through to the ground copper on both sides.

## Later revisions

Rev. 2 corrects all three silkscreen faults. On Rev. 2 and Rev. 3, the star beside each MAV-11 marks the **dot** (output) end. Rev. 3 also adds ground vias and clearer test point names.
