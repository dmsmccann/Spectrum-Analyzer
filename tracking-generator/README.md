# Simple tracking generator

A tracking generator puts out the frequency the spectrum analyzer is tuned to, and sweeps with it. Put a filter or amplifier between the generator and the analyzer input, and the screen shows its response from 0 to 70 MHz.

This is the K3NHI/K5IRK "Simple Tracking Generator" from Wes Hayward's note, [tgmod.pdf](tgmod.pdf). It is not the crystal-controlled generator in the November 1999 QST. It has a Rev 1 schematic but no PCB layout: the PCB file is empty.

## How it works

1. A sample of the analyzer's VCO comes in at J1. The VCO runs 110.7 MHz above the tuned frequency.
2. U1 mixes it with its own 110.7 MHz oscillator. The difference is the tuned frequency.
3. The low-pass filter removes everything above about 80 MHz.
4. Two amplifiers bring the output to about 0 dBm at J2.

## Changes in Rev 1

| Part | Rev 0 | Rev 1 | Reason |
|---|---|---|---|
| C15 | 0.01 pF | 0.01 µF | Blocked the signal: about 70 dB or more of loss |
| C18 | 0.01 pF | 0.01 µF | No supply filtering |
| R2 | 100 Ω | 100 kΩ | Fine tuning range was about half |
| C4 | 27 pF | 17 pF | Oscillator ran near 95 MHz |
| L1 coil | 1/8" diameter | 0.2" mean diameter | 6 turns at 1/8" gives about 33 nH, not 77 nH |
| R9 | 3.5 kΩ | 3.6 kΩ | Standard value, as the original appears to show |
| C8 | 10 | 10 pF | Missing unit |
| R35, R36, R37 | None | 75, 130, 75 Ω | 15 dB pad: the VCO board gives about -5 dBm and U1 needs -18 to -20 dBm |
| C16, C17 | 16 V | 25 V | The supply is +15 V, not +12 V |

The C4 and L1 changes are our calculations. The original drawing shows 27 pF, marked "make up of 2 - 3 smaller values as needed", and a 1/8" coil diameter.

## If you build it

- **Tune the oscillator to your analyzer's first IF,** nominally 110.7 MHz. Choose C4 so that C3 reaches it near midrange. 1 pF moves it about 2 MHz, so stray capacitance matters. Adjust C3 first, then RV1.
- **Expect some drift.** The oscillator is not crystal controlled. RV1 covers only about 80 kHz, and the 30 kHz filter will need more frequent readjustment than the 300 kHz filter.
- **Allow for about 125 mA at +15 V,** going by the simulation.
- **Shield it well.** Use a tight metal box and good feedthrough capacitors. Leakage at 110.7 MHz raises the analyzer's noise floor.
- **Put each 0.1 µF bypass right at the collectors** of Q3, Q5 and Q7. This is a note on the original drawing.
- **Check transistor pin order against the data sheet.** The schematic symbols are generic. The PN5179 is obsolete. The MMBT5179 and MMBTH81 are surface-mount versions of the two transistor types.

## Run the simulation

1. Open `tracking-generator.kicad_pro`, then the schematic.
2. Choose **Inspect > Simulator**. The saved workbook opens with it.
3. Run the first tab. The analyzer sweeps from 1 to 90 MHz. `P_OUT` is the output power (1 V = 1 dBm) and `F_TUNE` is the tuned frequency (1 V = 1 MHz).
4. Run the second tab to see the oscillator frequency, `F_OSC`, settle. Read the end of the trace.

TB1 is for simulation only. It supplies +15 V and the VCO signal, loads the output with 50 Ω, and calculates the power and frequencies.

| Tuned to | Output |
|---|---|
| 5 MHz | +2.4 dBm |
| 10 MHz | +2.2 dBm |
| 30 MHz | +1.4 dBm |
| 50 MHz | +0.3 dBm |
| 70 MHz | -1.7 dBm |
| 80 MHz | -5.6 dBm |

| Oscillator setting | Frequency |
|---|---|
| C3 at 1.6 pF | 112.72 MHz |
| C3 at 6 pF (as set) | 110.70 MHz |
| C3 at 8 pF | 110.33 MHz |
| RV1, end to end | About 80 kHz |

To change a setting, edit `Sim.Params` in the symbol's properties:

- **C3:** `SET` in pF
- **RV1:** `POS`, from 0 to 1
- **TB1:** `F1` and `F2` are the sweep limits in MHz. Set both to the same value for a fixed frequency. `PVCO` is the VCO sample level in dBm.

## Limits

- **Nothing here has been measured.** U1, U2, D1 and Q1 are approximate models built from typical figures.
- **Do not use it for noise, drift, spurious signals or leakage.** These are the hard parts of a real tracking generator, and the model leaves them out.
- **The simulated oscillator reads about 0.3 MHz low** because of the time step. The size of the tuning range is not affected much.
- **Stray capacitance is assumed** to be 1.5 pF.
