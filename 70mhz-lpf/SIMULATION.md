# Simulating the 70 MHz low-pass filter

1. Open `70mhz-lpf/70mhz-lpf.kicad_sch` and choose **Inspect > Simulator**.
2. Press **Run**.
3. Read the two traces in dB. **S21** is the gain through the filter, so a loss is negative. **S11** is the signal reflected at the input; a more negative figure is a better match.

TB701 on the schematic is a simulated test set with a 50 Ω source and a 50 Ω load. It is not on the board.

| Frequency | S21 | S11 |
|---|---|---|
| 1 MHz | -0.6 dB | -23 dB |
| 30 MHz | -0.9 dB | -18 dB |
| 50 MHz | -1.1 dB | -27 dB |
| 70 MHz | -1.9 dB | -25 dB |
| 80 MHz | -5.5 dB | -8 dB |
| 90 MHz | -21 dB | -1 dB |
| 110 MHz (first IF) | -46 dB | 0 dB |

The gain is 3 dB below its 1 MHz value at 78 MHz.

## Limits

- The inductor models use published worst-case resistance and Q for the Murata LQW18AN parts, so a real board may have slightly less loss.
- Track inductance, ground wiring, capacitor inductance and coupling between inductors are not modeled. Above about 150 MHz, a real board will not reach the very deep attenuation shown.
