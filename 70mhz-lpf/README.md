# 70 MHz low-pass filter Rev 0: checks and rework for the manufactured board

This page covers the manufactured board marked **"70MHz Low Pass Filter Rev 0"** (PCB file dated 2022-08-22, about 79 x 38 mm). Its connections, values and labels match the [Kanga US schematic](https://kangaus.com/documentation/New%20SA/70_MHZ_LPF_Sch.pdf). No track cuts are needed.

| # | Item | What to do |
|---|---|---|
| 1 | C704 (82 pF) may be missing | Check that it is fitted |
| 2 | Weak grounding | Add ground wires (recommended) |

![Component side of the Rev 0 board with C704 and the ground wire positions marked](rev0-rework.png)

## 1. Check C704

The filter needs **three** 82 pF capacitors: C702, C703 and C704. The parts order in `70mhz-lpf/70mhz-lp-filter.xlsx` lists only two, for C702 and C703.

Look for C704, then measure the capacitance from the J701 square pad to ground with nothing connected to J701 or J702. The inductors connect all five capacitors in parallel at a meter's low test frequency.

| Reading | Meaning |
|---|---|
| About 340 pF | All five capacitors are present |
| About 260 pF | One 82 pF capacitor is missing or not soldered |
| About 290 pF | One 47 pF capacitor is missing or not soldered |

The board and test leads can add several pF. If C704 is missing, fit an 82 pF, 50 V, C0G/NP0 capacitor, size 0603.

## 2. Improve the grounding

Both sides of the board have ground copper, but they join only at the J701 and J702 ground pads. Kanga's board has five vias at each capacitor.

1. At each blue dot, drill a hole of about 0.8 mm. The dots are about 3 mm below the ground end of each capacitor, clear of all tracks.
2. Scrape the solder mask off around the hole on both sides.
3. Push a short bare wire through, solder it on both sides and trim it.

Two wires at each capacitor is a good target, ten in all. Hayward used two for each capacitor on his own version.

## Checks with a meter

Disconnect J701 and J702.

| Measure between | Expected |
|---|---|
| J701 square pad and J702 square pad | No more than about 7.5 Ω, plus lead resistance |
| J701 square pad and ground | Open circuit |
| Ground copper, top to bottom | Near 0 Ω |

## Response test

Use a 50 Ω source and a 50 Ω load. Compare the level with the filter in place and with it bypassed. These losses are calculated. The Rev 0 column includes an estimate of the track inductance.

| Frequency | Rev 0, complete | Rev 0, C704 missing |
|---|---|---|
| 10 MHz | 0.7 dB | 0.7 dB |
| 30 MHz | 0.9 dB | 1.4 dB |
| 50 MHz | 1.1 dB | 2.8 dB |
| 60 MHz | 1.5 dB | 5 dB |
| 70 MHz | about 2.5 dB | about 9 dB |
| 110 MHz | more than 45 dB | more than 45 dB |

The clearest sign of a missing C704 is a large loss at 50 to 60 MHz. Rev 0 is also likely to roll off a few MHz early, because its tracks are long and thin.

## Rev 1

Rev 1 uses the same parts and circuit. It has short, wide tracks, five vias at each capacitor and more vias across the ground plane.

The board is smaller, at **44 x 25.5 mm**. The four M3 holes are now 36 mm apart horizontally and 17.5 mm apart vertically, so a Rev 1 board **does not fit Rev 0 mounting holes**.
