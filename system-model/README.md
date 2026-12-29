# Whole-analyzer simulation

This KiCad project simulates the complete spectrum analyzer and shows the trace on its screen. It is for simulation only. The wiring reference is [the hierarchical schematic](../hierarchical-schematic/).

Each block stands for one board. The blocks pass frequencies and levels as numbers instead of simulating the RF waveforms, so a full sweep takes seconds.

## Run it

1. Open `system-model.kicad_pro`, then the schematic.
2. Choose **Inspect > Simulator**. The saved workbook opens with two tabs.
3. Press **Run** on either tab.

| Tab | Horizontal axis | Shows |
|---|---|---|
| Transient | Time. 5 ms is one screen division | The sweep with noise and video filtering |
| DC | Screen divisions, 0 to 10 | A clean trace, with noise at its average height |

`V(/Screen)` is the trace height in divisions: 0 is the bottom of the screen and 8 is the top. At 10 dB per division the top is -30 dBm.

As saved, the screen covers 0 to 50 MHz. You should see:

| Frequency | Signal | Height |
|---|---|---|
| 0 | Zero spur, from LO leakage | 8 (off the top) |
| 10 MHz | -30 dBm | 7.9 |
| 20 MHz | -50 dBm | 5.9 |
| 30 MHz | -70 dBm | 4.0 |
| Between signals | Noise, about -105 dBm | About 0.5 |

Add `V(/Tune)` to read the tuned frequency, 1 V = 1 MHz.

## Change it

Edit `Sim.Params` on a block. The schematic lists every setting.

- **The sweep takes 10 × `TDIV`.** If you change `TDIV`, change the end time in the `.tran` command to match. For `TDIV=30`, use `.tran 10u 300m 0 10u`.
- **With the crystal filter, raise the IF gain** (`SET=0.96` on A8). It has about 12 dB more loss than the LC filter.
- **On the DC tab, use a small step with narrow filters or wide spans.** Otherwise it can step over a signal.

## Things to try

| Try | Settings | Result |
|---|---|---|
| Separate close signals | A1 `FA=10 PA=-30 FB=10.03 PB=-50 FC=9.95 PC=-60`, A7 `CENTER=10 SPAN=0.02 TDIV=30` | LC filter: one flat line. Crystal filter: three signals at 7.9, 5.9 and 5.0 |
| Sweep too fast | A6 `XTAL=1`, A8 `SET=0.96`, everything else as saved | All signals read about 7 dB low |
| 2 dB per division | A1 `PB=-32 PC=-40`, A9 `DBDIV=2` | Signals at 8.0, 6.9 and 2.8 |
| Video filter | A9 `VIDEO=1` | Less noise. Signals read 5 dB low and 0.2 MHz high |
| Heavy video filter | A9 `VIDEO=2` | Signals read about 44 dB low, unless the sweep is much slower |
| Image response | A1 `FA=61.4 PA=-10 PB=-300 PC=-300`, A7 `CENTER=40 SPAN=0.5` | A false signal at 40 MHz, about 75 dB down |

## Where the figures come from

| Block | Source |
|---|---|
| Filters | Response curves from the simulations of the 70 MHz, 110.7 MHz and resolution filter boards |
| Mixers, LO leakage, IF gain | The board simulations |
| Log amp | AD8307 data sheet figures, scaled to match the simulated IF and log amp board |
| 2 dB board | Its resistor values |
| Sweep speed | The time base simulation. The fastest sweep repeats every 24 ms, about 2 ms per division |
| Noise | W7ZOI's measured -105 dBm in the 300 kHz filter |
| Screen, 0.6 V at the bottom and 4.6 V at the top | W7ZOI's 2008 calibration procedure |

## Limits

- **Nothing here was measured on these boards.** Board gains add up, so real levels will need different gain settings.
- **2nd mixer gain is probably optimistic.** The simulation gives 14.8 dB and Kanga about 9 dB. Set `GAIN=9` on A5 to see the effect. The crystal filter then needs more IF gain than the board has.
- **Not modeled:** intermodulation, harmonics, overload, LO phase noise, mismatch between boards, drift, VCO tuning curvature and the sweep's return trace.
- **Fast sweeps** lower and widen signals correctly, but the ringing on the right side of the trace is not drawn.
- **Two signals inside the filter bandwidth** add as power. They do not beat.
- **Crystal filter noise is probably too low,** because noise from the IF amplifier is not included.
- The noise pattern is the same on every run.
