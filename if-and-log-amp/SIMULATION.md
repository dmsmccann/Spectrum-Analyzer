# Simulating the IF and log amp board

The Rev 3 schematic is ready to simulate in KiCad. It shows the bias voltages, gain, filter tuning and log output.

## Run it

1. Open `if-and-log-amp/if-and-log-amp.kicad_pro`, then the schematic.
2. Choose **Inspect > Simulator**. The saved workbook opens with it.
3. Run the simulation. It covers 100 µs.
4. Read each trace at the **end** of the run.

| Trace | What it shows |
|---|---|
| `P_LOG` | Signal level at the AD8307, 1 V = 1 dBm |
| `GAIN` | Gain from the input to the AD8307, 1 V = 1 dB |
| `Out` | DC output of the board, in volts |

TB301 supplies the input signal and the 10 kΩ calibration pot load. It is not on the board.

## Change it

- **Input signal:** edit `Sim.Params` on TB301. `F` is in MHz and `PIN` is in dBm.
- **Gain control:** edit `SET` on R1, from 0 to 1.
- **Filter:** edit `SET` on C313 (pF) and `L` on L301 (µH).
- **Filter response:** add an AC analysis tab, 801 linear points from 9 MHz to 13 MHz, and plot the gain of `V(/LOG_IN)`. Its dB value is the gain directly.

## Results at 10.7 MHz

L301 at 0.9 µH and C313 at 16 pF.

Gain control:

| R1 setting | Gain |
|---|---|
| 0 | 8 dB |
| 0.5 | 33 dB |
| 1 | 50 dB |

These are from the AC analysis. The `GAIN` trace reads about 2 dB lower. W7ZOI gives the range as 10 to 50 dB.

Log output, with R1 at 0.5:

| Input | AD8307 output | Board output |
|---|---|---|
| -70 dBm | 1.12 V | 4.3 V |
| -60 dBm | 1.37 V | 5.3 V |
| -50 dBm | 1.62 V | 6.3 V |
| -40 dBm | 1.88 V | 7.2 V |
| -30 dBm | 2.14 V | 8.2 V |
| -20 dBm | 2.36 V | 9.1 V |

## Limits

- **The AD8307 model is approximate.** It is built from data sheet figures for slope, intercept and input impedance. It does not model noise, or errors at the ends of the range.
- **The LM317 model reads high.** It gives 10.7 V on the +10 V supply. The resistor values give 10.3 V.
- **No stray capacitance is included,** so C313 will need less capacitance on a real board.
- **Do not use it for noise, distortion or start-up.**
