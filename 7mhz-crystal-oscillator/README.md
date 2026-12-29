# 7 MHz calibration oscillator

A small 9 V battery-powered signal source for calibrating the spectrum analyzer. The circuit is Wes Hayward W7ZOI's, from the last page of `literature/SA_Oct08.pdf`. Ours was built ugly-style, so there is no PCB, and the PCB file is empty on purpose.

The schematic matches Hayward's drawing. TB1 is for simulation only and is not part of the oscillator.

## Run the simulation

1. Open `7mhz-crystal-oscillator.kicad_pro`, then the schematic.
2. Choose **Inspect > Simulator**. The saved workbook opens with it.
3. Run the first tab. It shows the output power at 7, 14 and 21 MHz as the oscillator starts. Read 1 V as 1 dBm: -25.9 V means -25.9 dBm.
4. Read the traces at the **end** of the run, after they level off.
5. The second tab shows the output waveform after it has settled.

## What TB1 does

TB1 is the yellow block on the schematic. It stands in for test equipment: a 50 Ω load and three power meters, one each for 7, 14 and 21 MHz. It exists only in the simulation, so there is nothing to build.

It is needed because the simulator plots volts, not dBm. TB1 calculates the power and puts out a voltage with the same number.

| Pin | Purpose |
|---|---|
| `IN` | Connects to the oscillator output, through the `Out` label |
| `COM` | Ground |
| `P_7`, `P_14`, `P_21` | Power at 7, 14 and 21 MHz, 1 V = 1 dBm |

### How it works

1. **It loads the output.** A 50 Ω resistor from `IN` to `COM` takes the place of the analyzer's input.
2. **It picks out one frequency.** Each meter multiplies the output by a sine and a cosine at its own frequency. The part of the signal at that frequency becomes a steady voltage, and everything else becomes a rapid ripple.
3. **It removes the ripple.** Low-pass filters leave only the steady voltages. Combining the sine and cosine results gives the peak voltage at that frequency, whatever its phase.
4. **It converts to dBm.** This is the usual formula for power into 50 Ω:

   dBm = 10 × log₁₀( Vpeak² / (2 × 50 Ω) / 0.001 W )

For example, the 7 MHz part of the output is about 16 mV peak. That is 0.0026 mW, or -25.9 dBm.

### Reading the traces

- **Ignore the "V" on the axis** for `P_7`, `P_14` and `P_21`. The `Out` trace on the second tab is in real volts.
- **The traces start at -80.** That is the lowest value the meters show, and it means no signal yet. They level off after about 210 µs.
- **Each trace covers one frequency.** An oscilloscope shows all the harmonics together, about 48 mV peak to peak. Converting that directly to dBm gives a higher number than `P_7`.

The meter formulas are in the `DBM` section of `7mhz-crystal-oscillator-spice/7mhz-crystal-oscillator.lib`. TB1's `F` setting (7.07) tells the meters where to look, in MHz. It is slightly above 7.05 because the simulated crystal runs a little high. You do not need to change it.

## Results

| | Simulation | Hayward |
|---|---|---|
| 7 MHz (`P_7`) | -25.9 dBm | -27 dBm |
| 14 MHz (`P_14`) | -28.9 dBm | "A few dB down" |
| 21 MHz (`P_21`) | -33.8 dBm | "A few dB down" |
| Battery current | 0.40 mA | About 0.4 mA |

The output depends on the crystal's series resistance, which varies from one crystal to another:

| `RS` | 7 MHz | 14 MHz | 21 MHz |
|---|---|---|---|
| 5 Ω | -25.0 dBm | -26.5 dBm | -28.9 dBm |
| 10 Ω (as set) | -25.9 dBm | -28.9 dBm | -33.8 dBm |
| 15 Ω | -26.9 dBm | -31.9 dBm | -39.6 dBm |
| 20 Ω | -28.5 dBm | -36.4 dBm | -47.6 dBm |
| 25 Ω | -32.8 dBm | -46.2 dBm | -63.1 dBm |
| 30 Ω | Does not start | | |

It also falls as the battery runs down, by about 1.5 dB per volt (10 Ω crystal):

| Battery | 7 MHz |
|---|---|
| 9 V | -25.9 dBm |
| 8 V | -27.3 dBm |
| 7 V | -29.1 dBm |

## Using it to calibrate the analyzer

- **Measure your own output level.** Do not rely on -27 dBm or on the simulation. Use a fresh battery each time you calibrate.
- **The analyzer's reference level is -30 dBm.** If yours measures -27 dBm, a 3 dB, 50 Ω pad brings it to -30 dBm: 300 Ω, 18 Ω in series, 300 Ω.
- **A meter that reads total power will read high,** because the harmonics are strong. Use a low-pass filter ahead of it, or measure the 7 MHz line by itself.

## Change it

Edit `Sim.Params` in the symbol's properties:

- **Y1:** `RS` is the crystal's series resistance in ohms. Above about 15 Ω it starts more slowly, so lengthen the run in the `.tran` line: 1 ms for 20 Ω, 1.5 ms for 25 Ω.
- **SW1:** `ON=1` is closed, `ON=0` is open.
- **BT1:** change the value to try another battery voltage.

## Limits

- **The crystal starts 100 times faster than a real one,** so that the run takes seconds. The power levels are not affected.
- **Do not use the simulated frequency.** The model shifts it by tens of kHz. A real crystal in this circuit runs only a few hundred hertz above its series resonance.
- **The crystal's 10 Ω is an assumed value,** not a measurement of the one we used.
- **`7mhz oscillator.asc` (LTspice) and `xtal.lib` are the earlier models.** Both give the crystal 972 Ω, which is too much for this circuit to start. The KiCad schematic no longer uses `xtal.lib`.
