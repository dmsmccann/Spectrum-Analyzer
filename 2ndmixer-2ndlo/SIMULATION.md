# Simulating the 2nd mixer and 2nd LO board

The Rev 3 schematic is ready to simulate in KiCad. It shows the oscillator starting, the LO level, mixer loss, and the gain from 110.7 MHz to 10.7 MHz.

## Run it

1. Open `2ndmixer-2ndlo/2ndmixer-2ndlo.kicad_pro`, then the schematic.
2. Choose **Inspect > Simulator**. The saved workbook opens with it.
3. Run the simulation. It covers 12 µs.
4. Read each trace at the **end** of the run. 1 V means 1 dBm, 1 dB or, for `F_LO`, 1 MHz.

TB201 supplies the input signal and the 50 Ω load. It is not on the board.

## Results with the values as drawn

-35 dBm in at 110.7 MHz, C299 set to 40 pF:

| Trace | What it shows | Result |
|---|---|---|
| `P_LO` | LO level at the mixer | +11.2 dBm |
| `F_LO` | LO frequency | 99.7 MHz |
| `LOSS_MIX` | Mixer conversion loss | 7.3 dB |
| `P_IF` | Output at 10.7 MHz | -20.3 dBm |
| `GAIN_NET` | Input to output | +14.8 dB |

The LO is below the +17 dBm the mixer is rated for. Reducing the pad helps:

| Pad | R206, R208 | R207 | LO level | Mixer loss | Net gain |
|---|---|---|---|---|---|
| 6 dB (as drawn) | 150 Ω | 36 Ω | +11.2 dBm | 7.3 dB | 14.8 dB |
| 3 dB | 300 Ω | 18 Ω | +13.9 dBm | 6.6 dB | 15.5 dB |
| None | 1 MΩ | 0.01 Ω | +16.4 dBm | 6.2 dB | 15.9 dB |

As a comparison, QST's original oscillator values gave +14.5 dBm in the same model.

Trimmer setting:

| C299 | LO level after 20 µs |
|---|---|
| 36 pF | Not started |
| 37 pF | +6 dBm |
| 38 pF | +9 dBm |
| 39 to 41 pF | About +11 dBm |
| 42 pF | +10 dBm |
| 44 pF | Not started |

The real setting will differ because the board has stray capacitance. The narrow range is why the alignment steps in [README.md](README.md) matter.

## Change it

- **Input signal:** edit `Sim.Params` on TB201. `FRF` is the frequency in MHz and `PRF` is the power in dBm.
- **Trimmer:** edit `Sim.Params` on C299. `SET` is in pF.
- **Alignment:** to imitate the 51 Ω test, exclude Y201 from simulation and connect a 51 Ω resistor in its place.
- **Slow start:** if `P_LO` is still rising at 12 µs, lengthen the run to 20 µs in the `.tran` line.

## Limits

- **The crystal is simplified.** Its Q is lowered to about 500 so that it starts quickly. The frequency error, starting time and noise do not represent a real crystal.
- **The MAV-11, mixer and 2N5109 models are approximate.** They are built from data sheet figures and are not manufacturer models. Do not use them for noise, intermodulation or spurious signals.
- **The mixer model has no LO leakage.**
- **`LOSS_MIX` includes a 1.75 dB correction**, because the network after the mixer is not 50 Ω at 10.7 MHz.
- **Gain is probably optimistic.** Kanga gives about 9 dB for the board.
- **The model covers the ADE-1HW,** at 6.0 dB typical loss. The ADE-1H is typically 5.3 dB.
