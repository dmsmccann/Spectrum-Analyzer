# 15 V supply: built board against the KiCad simulation

This study records the supply at each stage (transformer, raw DC, regulated DC) and draws the measurements over the schematic's own ngspice simulation.

## Simple version: show how it works

This needs no load, no heat sinks and only two captures. Read [Safety](#safety) first, and leave everything else disconnected from J902.

Both Siglent channels: 10x, DC coupled, 10 V/div, 10 ms/div, triggered on CH1. Both M2K channels: ±25 V range. Every ground clip, and the M2K's 1-, 2- and ground, goes to **J902 middle**.

| File in `data/` | Channel 1 | Channel 2 | Shows |
|---|---|---|---|
| `transformer.csv` (Siglent) | J901 top | J901 bottom | Two AC signals, out of phase |
| `raw.csv` (Siglent, trigger on Auto) | U901 left pin | U902 middle pin | Smoothed DC |
| `outputs.csv` (M2K, with either one) | J902 bottom | J902 top | +15 V and -15 V |

Then run:

```
python3 compare.py --simple --ratio 7.14
```

It writes `results/how-it-works.svg`. The rectifier stage is simulated only, because C910 and C911 smooth its output on the real board. Do not remove them to see it.

### Results, 2026-12-30

The built board, with no load, against the simulation at 7.14:1 and 120.2 V mains:

![Four stages of the supply, measured and simulated: transformer AC, rectified DC, smoothed DC and regulated DC](results/how-it-works-2026-12-30.svg)

Wide pale lines are the built board. Thin lines are the simulation. Stage 2 is simulated only.

| Quantity | Simulated | Measured |
|---|---|---|
| Transformer positive peak (J901 top) | 23.5 V | 23.8 V |
| Transformer negative peak (J901 top) | -23.5 V | -24.0 V |
| 7815 input | 22.7 V | 23.3 V |
| 7915 input | -22.7 V | -23.1 V |
| +15 V output | 15.0 V | 14.5 V* |
| -15 V output | -15.0 V | -14.9 V* |

\* The M2K was not calibrated and was used with 10x probes, so these need checking with a DC meter.

The transformer and raw DC were captured one after the other, not at the same time. The measured transformer peaks are flatter than the simulated sine wave. Distorted mains is the likely cause, but the mains was not measured.

The rest of this page is the full version, with a load.

## What you need

- Siglent scope with two 10x probes
- ADALM2000 (M2K) with Scopy
- A load, either:
  - **one 50 Ω dummy load**, moved from one output to the other. See [Using one dummy load](#using-one-dummy-load).
  - two 50 Ω, 10 W resistors, one per output
- A heat sink on each loaded regulator, which dissipates about 2 W. **Insulate U902's tab**, which is at about -20 V.

The 50 Ω value matches R903 and R904 in the schematic. Each load dissipates 4.5 W.

Without heat sinks, use 150 Ω on each output instead and add `--load 150` to the command below. Ten 1.5 kΩ, 1/4 W resistors in parallel make one. Ripple is then about 0.11 V p-p, so set CH2 to 20 mV/div for the ripple captures.

### Using one dummy load

1. With nothing connected to it, measure the dummy load from center pin to shell. It must read about 50 Ω. If it reads open or very different, it is not a plain resistor and will not work at DC.
2. Check that it is rated for at least 5 W continuous.
3. For captures 1 and 2, connect the center pin to J902 **bottom** (+15 V) and the shell to J902 **middle**. Save the M2K file as `outputs.csv`.
4. Switch off, unplug and discharge the capacitors.
5. For captures 3 and 4, move the center pin to J902 **top** (-15 V). Leave the shell on J902 middle. Save a second M2K file as `outputs_neg.csv`.
6. Add `--one-load` to every `compare.py` command.

## Safety

- Connect only to the low-voltage side. Never probe the transformer primary, fuse or switch.
- **Every ground clip goes to common (J902 middle) and nowhere else.** The scope's ground clips are connected to mains earth, so a clip on any other point is a short circuit.
- Keep the M2K off the transformer and raw DC points. They come close to its ±25 V input limit.
- Unplug and discharge C902, C903, C910 and C911 through about 1 kΩ, 1 W before moving clips or loads.

## Connections

| Input | Connect to | Signal in KiCad |
|---|---|---|
| Siglent CH1 | J901 top | `V(/TRAN_OUT1)` |
| Siglent CH2, captures 1 and 2 | U901 left pin | `V(/7815_IN)` |
| Siglent CH2, captures 3 and 4 | U902 middle pin | `V(/7915_IN)` |
| M2K 1+ | J902 bottom | `V(/+15_REGULATED)` |
| M2K 2+ | J902 top | `V(/-15_REGULATED)` |
| M2K 1-, 2- and ground; both probe clips | J902 middle | `GND` |

The two instruments do not need a shared trigger. The regulated outputs are almost pure DC, so their timing does not matter. CH1 stays on the transformer in every Siglent capture, and the script uses it to line them up.

## Record

Set the Siglent to:

- 10x on both channels, matching the probes
- 10 ms/div, triggered on CH1, rising, at 0 V
- CH1 DC coupled, 10 V/div
- the shortest memory depth that keeps at least 7000 points, so the CSV files stay small

Set both M2K channels to the ±25 V range and record at least 100 ms. Let the board run for 5 minutes with the loads on, then save these files in `data/`:

| Capture | File | CH2 setting |
|---|---|---|
| 1 | `pos_dc.csv` | DC coupled, 10 V/div |
| 2 | `pos_ripple.csv` | **AC** coupled, 100 mV/div |
| 3 | `neg_dc.csv` | DC coupled, 10 V/div |
| 4 | `neg_ripple.csv` | **AC** coupled, 100 mV/div |
| With capture 1 | `outputs.csv` | From Scopy: channel 1 is +15 V, channel 2 is -15 V |

Export CSV files with both channels in each. Also write down the measured resistance of each load, and DC meter readings at J902 and at both regulator inputs.

## Compare

From this folder:

```
python3 compare.py
```

It exports the netlist from `15v-supply.kicad_sch`, runs it in ngspice, and writes to `results/`:

- `comparison.svg`: the plot, with measured as wide pale lines and simulated as thin dark lines
- `comparison.csv`: the simulated and measured values
- `simulation.csv`: one mains cycle of simulated data

It does not change the schematic. Missing captures are skipped, so you can run it after each one. Then try the corrected transformer:

```
python3 compare.py --ratio 7.14
```

Use `--load` for your measured load resistance and `--mains` for your mains voltage, if you know it from a plug-in power meter.

To see the same signals in KiCad, open the simulator, set the command to `.tran 20u 0.6 0.5`, and plot the five signals in the connections table.

## What to expect

With 50 Ω loads and 120.2 V mains:

| Quantity | Schematic as drawn (8:1) | Transformer at 7.14:1 |
|---|---|---|
| Transformer peak | 19.3 V | 21.7 V |
| 7815 input, mean | +18.3 V | +20.6 V |
| 7915 input, mean | -18.3 V | -20.6 V |
| Ripple at each regulator input | 0.28 to 0.29 V p-p | 0.28 to 0.29 V p-p |
| Outputs | ±15.0 V | ±15.0 V |

![Simulated voltages and ripple with a 50 ohm load on each output](results/predicted-50-ohm-load.svg)

This plot is a prediction for the 7.14:1 column. **Nothing in it has been measured yet.**

**The transformer model probably reads low.** Its 8:1 ratio gives 15 V per half with no load, but a "30 V CT" rating normally applies at full load. With no load, the 7815 input is 20.2 V in the model at 8:1, 22.7 V at 7.14:1, and measured **23.11 V** on the built board (2026-12-29).

## Reading the result

| Difference | Likely cause |
|---|---|
| Transformer and both raw voltages are off by the same percentage | Transformer ratio or mains voltage |
| Voltages match with no load but not with the loads on | Transformer winding resistance |
| Ripple is off on both sides | Load resistance |
| Ripple is high on one side only | C910 (+) or C911 (-) is low in value |
| Ripple repeats at 60 Hz, not 120 Hz | One diode or half-winding is not conducting |
| An output is outside 14.4 to 15.6 V | Regulator, or not enough input voltage |

Ripple within about 20 % is a good match, because electrolytic capacitors usually have a ±20 % tolerance.

## Limits

- The output noise and ripple are too small to compare here. They are below what the M2K resolves on its ±25 V range.
- The simulation uses a pure sine wave. Real mains often has flattened peaks.
- The regulator models give nominal output voltages, not those of your parts.
