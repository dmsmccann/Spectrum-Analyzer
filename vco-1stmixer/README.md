# VCO and 1st mixer Rev. 1: what to look for on the manufactured board

This page covers the manufactured board marked **"VCO / 1st Mixer Rev. 1"** (PCB file dated 2022-12-11). Its wiring is correct: every connection matches the [Kanga US schematic](https://kangaus.com/documentation/New%20SA/VCO_SCH.pdf). No track cuts or jumpers are needed.

The faults are in the silkscreen. If you fit three of the parts the way it suggests, they go in backwards.

| # | Part | What to look for |
|---|---|---|
| 1 | U102 and U103 (MAV-11) | The printed star is at the **input**. The dot on the part marks the **output**. |
| 2 | U104 (TUF-1H) | The printed outline is on the wrong side of the pins |
| 3 | J103 (VCO Sample) | Marked "In", but it is an output |

> **Warning:** do not apply power until you have checked U102, U103 and U104. A reversed MAV-11 has its supply on the input pin and may be damaged.

![Component side of the Rev. 1 board with the correct part positions marked](rev1-check.png)

All directions are for the **component side, with the board text upright**.

## 1. U102 and U103: dot to the right

- **Correct:** the dot is on the **right**, away from the printed star. The right-hand lead is pin 3, the output.
- **Wrong:** the dot is on the left, next to the star.

The lead opposite the dot is the input, and may have a diagonal cut at its end.

If one is backwards, remove it and fit a new one if power has been applied. Otherwise you can turn the original around.

## 2. U104: body to the left

- **Correct:** pin 1 is in the **square pad**, at the bottom of the row. A blue bead around the pin, on the underside, marks it. The body extends about 4 mm to the **left** of the pins and covers little of the printed outline.
- **Wrong:** the body sits inside the printed outline. This reverses the pins, so LO and RF are swapped and the RF input is grounded.

If it is backwards, remove it, clear the holes and refit it. Use the pin order, not the outline.

## 3. J103: relabel it

Mark J103 "Out". The square pad is the signal and the round pad is ground.

## Parts that are marked correctly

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

Connect +15 V to J105 through a current-limited supply set to about 200 mA. Leave the JP101 jumper off. Switch off at once if a part gets too hot to touch.

| Point | Expected |
|---|---|
| Supply current | About 140 mA |
| TP101 (POS-200 supply) | About 12 V |
| TP103 and TP105 (MAV-11 outputs) | About 5.5 V each |

A MAV-11 output that is far from 5.5 V suggests that the part is reversed, damaged or oscillating.

**LO level:** with the jumper off, connect a 50 Ω power meter to the square JP101 pin and ground. The original QST article calls for **+16 to +18 dBm**. If the level is low, reduce the loss of the pad R106, R108 and R110. Refit the jumper when you finish.

## Known weakness

The board has no ground vias near the MAV-11s, so their ground leads are 8 to 17 mm from the nearest plated ground hole. If an amplifier is unstable or its gain is low, drill a small hole beside each ground lead, clear of the tracks on both sides, and solder a short wire through to the ground copper on both sides.

## Later revisions

Rev. 2 corrects all three silkscreen faults. On Rev. 2 and Rev. 3, the star beside each MAV-11 marks the **dot** (output) end. Rev. 3 also adds ground vias and clearer test point names.
