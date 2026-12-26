# Simulating the VCO and 1st mixer

The Rev 3 schematic (`vco-1stmixer/vco-1stmixer.kicad_sch`) is ready to simulate. It shows the signal level at each stage, the mixer loss and the overall gain.

## Run it

1. Open the schematic and choose **Inspect > Simulator**.
2. Press **Run**. It takes a few seconds.
3. Read each trace at its **right-hand end** (1.5 µs). One volt means 1 dBm or 1 dB. Earlier values have not settled.

To change the test signal, edit the `Sim.Params` field of **TB101**:

- `FRF`: input frequency in MHz. Use a whole number from 1 to 90.
- `PRF`: input power in dBm.

TB101 is a simulated test bench and is not on the board. It tunes the VCO to FRF + 110 MHz, feeds RF In, loads the outputs with 50 Ω and measures the levels.

## What it measures

| Trace | Meaning | Result at 50 MHz, -30 dBm in |
|---|---|---|
| `P_VCO` | POS-200 output | +10.1 dBm |
| `P_LO` | LO drive at the mixer | +15.7 dBm |
| `P_SAMPLE` | VCO Sample output | -4.7 dBm |
| `P_MIX` | Mixer output at 110 MHz | -36.0 dBm |
| `P_PAD` | After the 6 dB IF pad | -41.9 dBm |
| `P_IF` | 1st IF output at 110 MHz | -29.6 dBm |
| `P_LEAK` | LO leaking out of the 1st IF output | -25.8 dBm |
| `LOSS_MIX` | Mixer conversion loss | 6.0 dB |
| `GAIN_NET` | RF In to 1st IF Out | +0.4 dB |

`P_SAMPLE` and `P_PAD` are not plotted at first. Tick them in the simulator's signal list to add them.

Across the analyzer's range, at -30 dBm in:

| Input | LO drive | Mixer loss | Net gain |
|---|---|---|---|
| 1 MHz | +16.2 dBm | 5.9 dB | +0.5 dB |
| 10 MHz | +16.2 dBm | 5.9 dB | +0.5 dB |
| 30 MHz | +16.0 dBm | 6.0 dB | +0.4 dB |
| 50 MHz | +15.7 dBm | 6.0 dB | +0.4 dB |
| 70 MHz | +15.3 dBm | 6.1 dB | +0.3 dB |

The LO drive falls just below the +16 to +18 dBm in the QST article at the high end. Changing the LO pad to about 3 dB (R106 and R110 = 300 Ω, R108 = 18 Ω) raised it to +17.6 dBm at 50 MHz. Measure a real board before changing the pad.

## Limits

The POS-200, MAV-11 and TUF-1H models are simplified ones, written for this project from typical data sheet figures. Mini-Circuits did not supply them. They are in `vco-1stmixer/vco-1stmixer-spice/vco-1stmixer.lib`.

- **Useful for:** levels, loss, gain, bias and the effect of changing pads.
- **Not modeled:** noise, spurious signals, intermodulation, impedance mismatch, board layout or oscillation.
- **Estimated:** how mixer loss rises with low LO drive. The data sheet gives loss only at +17 dBm.
