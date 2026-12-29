# Simulating the resolution filter board

The Rev 2 schematic is ready to simulate in KiCad. It shows the response of either filter, selected by the relays.

## Run it

1. Open `resolution-filters/resolution-filters.kicad_pro`, then the schematic.
2. Choose **Inspect > Simulator**. The saved workbook opens with two tabs.
3. Set `ON` in `Sim.Params` on SW501 and run the matching tab.

| SW501 | Filter | Tab |
|---|---|---|
| `ON=1` (as saved) | Crystal | First, 10.67 to 10.73 MHz |
| `ON=0` | LC | Second, 9.7 to 11.7 MHz |

The gain of `V(/Out)` in dB is the gain of the board, with 50 Ω in and out.

TB501 supplies the signal, the 50 Ω load and +15 V. It is not on the board.

## Change it

- **Trimmers:** edit `Sim.Params` on C503, C506, C509, C512 and C518 to C523.
- **LC coils:** edit `L` (µH) or `Q` on L501 to L504.

## Results

| | LC filter | Crystal filter |
|---|---|---|
| Gain at 10.7 MHz | -8.8 dB | -20.4 dB |
| 3 dB bandwidth | 344 kHz | 11.8 kHz |
| 40 dB bandwidth | 1.23 MHz | 25 kHz |
| Trimmers | 35 pF at the ends, 33.5 pF in the middle | C518, C523 3.8 pF. C519, C522 4.6 pF. C520, C521 2 pF |

The relay coils sit at 11.7 V when +15 V is on.

## Limits

- **The crystal filter model is approximate.** It is built from the ECS-10.7-15B's published bandwidth, impedance and number of poles, not from measurements. Use it to see how the circuit behaves, not to predict exact loss, ripple or trimmer settings.
- **It does not model the 7.5B.**
- **Stray capacitance is not included,** so real trimmer settings will be lower. Stopband rejection on a real board will be worse than simulated.
