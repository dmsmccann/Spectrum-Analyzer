# Simulating the 110.7 MHz band-pass filter

1. Open `110mhz.kicad_sch` and choose **Inspect > Simulator**.
2. Press **Run**.
3. Read the two traces in dB. **S21** is the gain through the filter, so a loss is negative. **S11** is the signal reflected at the input; a more negative figure is a better match.

TB601 is a simulated test set with a 50 Ω source and a 50 Ω load. It is not in the filter.

| Frequency | S21 | S11 |
|---|---|---|
| 89.3 MHz (image) | -80 dB | 0 dB |
| 100 MHz (second LO) | -62 dB | 0 dB |
| 110 MHz | -6.4 dB | -12 dB |
| **110.7 MHz** | **-4.9 dB** | **-29 dB** |
| 111.4 MHz | -6.3 dB | -13 dB |
| 120 MHz | -59 dB | 0 dB |

## Try changes

- **Trimmers:** edit `Sim.Params` on C602, C604 or C606, for example `c=7.32p`.
- **Coupling:** edit the value of C603 and C605. More capacitance gives a wider response, then several peaks.
- **Coil quality:** edit `R1` in `110mhz-spice/110mhz.lib`. It is 208.7 divided by the coil Q, which is set to 200.

## Limits

- The trimmer settings are for ideal parts. Stray capacitance and coil tolerance mean that the real settings will differ, so align the filter by measurement.
- Leakage around the shields, lid contact and the coils' UHF responses are not modeled.
