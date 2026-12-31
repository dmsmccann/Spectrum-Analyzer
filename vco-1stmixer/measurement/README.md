# Rev. 2 VCO and first mixer bench log

**2026-12-31 · Paused at the LO drive check.** The oscillator covers 110–180 MHz. Both instruments indicated about **+6.5 dBm at JP101** after adding the nominal 20 dB attenuation. Hayward's target is **+16 to +18 dBm**. Both readings used the same mini-grabber lead and attenuator, so the source of the discrepancy is still open. The mixer conversion test is pending.

## Resume here

The last hookup was the NanoVNA-H4 with SMA cables and a barrel. JP101 was last removed for the LO test. Check its physical state before powering up. A short RG-316 cable with a BNC on one end is available. The direct coax test has yet to be run.

1. Power down both boards. Disconnect the NanoVNA and remove the JP101 shunt. With the [Rev. 2 board lettering upright](../rev2-top.png), find **Jumper** above **VCO Sample**. Solder the RG-316 center to **JP101 pin 1, the left square pad** on the C110 side. Connect the braid to a nearby verified PCB ground with the shortest practical lead. **The right jumper pin feeds U104 and is not ground.** Check for stray braid strands and shorts.
2. Leave J103 open. Connect the BNC to the KT3-2N-90/1S set to **20 dB**, then to the Siglent SDS1202X-E CH2 through the external 50 Ω feedthrough. Use the same adapters as the earlier LO test. CH2 settings were 1×, DC, 1 MΩ, bandwidth limit off, 100 mV/div and 1 µs/div. The external feedthrough supplies the 50 Ω load.
3. Connect timebase J8 to J101. On Rev. 2, J105 **right square pad is +15 V** and left is ground. Power up, set Span fully CCW (minimum after rewiring), Fine Tune near midpoint and adjust Tune for **6.00 V at J101** on the DVM. Expect roughly 132 MHz.
4. Repeat the CH2 measurement. Temporarily disable CH1 for 1 GSa/s, take seven captures, and restore CH1. Record the median fundamental frequency and sine amplitude. The previous result was **134 mVpp**. With exactly 20 dB loss, the target at CH2 is **399–502 mVpp**. Compare with the Hayward meter through the same pad, removing the scope and its feedthrough when using the meter.
5. If the reading stays low, check the complete RF test path with a known VHF source or a matched through reference. Then inspect the POS-200 output, R106/R108/R110 input pad, U103 bias and gain, C110 and grounding. Avoid changing pad values on the evidence so far.

## LO drive measurements

JP101 open, signal on its square pin, ground at J103 pin 2. J103 pin 1 samples the LO through **R115 (470 Ω)**. The initial 3.998 V detector reading was taken at J103 and is excluded from the JP101 results.

| Instrument | Nominal pad | Reading | Power at instrument | Estimated JP101 |
|---|---:|---:|---:|---:|
| Hayward AD8307, DVM on LM358 output | 20 dB | 4.499 V | −13.69 dBm | +6.31 dBm |
| Hayward AD8307, DVM on LM358 output | 30 dB | 3.944 V | −22.75 dBm | +7.25 dBm |
| Siglent CH2, 50 Ω, 131.52 MHz | 20 dB | 134 mVpp | −13.47 dBm | +6.53 dBm |

The 20 dB results agree within 0.22 dB. The AD8307 estimate uses `16.3353 × Vout − 87.1810` dBm, calibrated only at 10–30 MHz. Its VHF accuracy is unverified. Scope values use the fundamental into 50 Ω, with `P(dBm) = 10 log10(1000 × Vpp² / (8 × 50))` for Vpp in volts. The mini-grabbers, cables and instrument frequency response remain sources of uncertainty.

### Attenuator check

NanoVNA-H4, three S21 sweeps per setting, 110–180 MHz in 1 MHz steps. With identical cables and N adapters, the **additional** loss from 0 to 20 dB was **19.37 dB at 132 MHz** and 19.36–19.39 dB across the band.

| Frequency | S21 at 0 dB | S21 at 20 dB | Step loss |
|---|---:|---:|---:|
| 110 MHz | −2.65 dB | −22.04 dB | 19.39 dB |
| 132 MHz | −2.82 dB | −22.19 dB | 19.37 dB |
| 150 MHz | −2.89 dB | −22.25 dB | 19.36 dB |
| 180 MHz | −2.97 dB | −22.34 dB | 19.38 dB |

**Discard the 20.60 dB absolute correction and the derived +7.13 dBm estimate.** The barrel reference used different SMA cables because an N barrel was unavailable. Absolute insertion loss remains unknown. For a repeat, use the original cables with a suitable N through. Keep the powered LO disconnected from the VNA.

## Completed checks

### DC bias

JP101 removed, J105 measured 14.97 V. Both metal cases measured near 0 Ω to ground. The supply input passed the short check. C111 is installed. The bench supply has no current readout or adjustable current limit.

| Rev. 2 test point | Resistance to +15 V, power off | Measured DC | Simulated DC |
|---|---:|---:|---:|
| TP101 VCC | 146 Ω | 12.43 V | 12.00 V |
| TP105 MAV-11 POS (U103) | 152 Ω | 5.122 V | 5.52 V |
| TP103 MAV-11 TUF (U102) | 160 Ω | 5.207 V | 5.41 V |

Summing voltage drops divided by the measured in-circuit resistances gives approximately **143 mA** versus **138.5 mA** modeled. This is an estimate. The separate **TUF1H Out** pad is the mixer output.

### Tuning and VCO sample

JP101 fitted. The timebase Tune and Span outer leads were reversed before testing. Clockwise Tune raises frequency. J101 ranged from 0.50 to 13.5 V, with roughly 90.5 to 193.4 MHz observed. The plot uses the eleven intermediate DVM settings and median frequencies from seven J103 captures each. The model uses the POS-200 typical tuning curve. Measured frequencies ran 2.25–5.39 MHz above the model.

![Measured Rev. 2 tuning curve and frequency difference from the simulation](rev2-tuning.png)

Frequency measurements used a 10× probe. For sample power we switched to a BNC mini-grabber lead and 50 Ω termination on CH2. The 10× probe's apparent dip near 156 MHz disappeared. These readings characterize the sample port only.

| J101 | Measured frequency | J103 measured | J103 simulated |
|---|---:|---:|---:|
| 6.00 V | 132.13 MHz | −7.60 dBm | −4.24 dBm |
| 9.02 V | 156.42 MHz | −1.93 dBm | −4.55 dBm |
| 12.03 V | 180.96 MHz | −3.40 dBm | −4.97 dBm |
| 6.01 V, repeat | 131.87 MHz | −7.85 dBm | −4.24 dBm |
| 6.01 V, ground moved to J103 pin 2 | 131.86 MHz | −8.06 dBm | −4.24 dBm |

## After the LO check

Power down, remove the temporary coax and reinstall JP101. Check that the Siglent SDG1032X is online. Start with a **20 MHz, −30 dBm** RF signal into J104 and tune the LO to **130 MHz** for a **110 MHz** difference product. For a 110.7 MHz IF use 130.7 MHz. Measure the desired component at J102 into 50 Ω with the scope FFT. A broadband meter also sees LO leakage. Expect roughly unity overall gain from the [simulation](../SIMULATION.md). Check individual stages if the board gain is low.

Bench connections used the scope at `192.168.1.157` (SCPI port 5025) and the H4 on `rpi4.local` at `/dev/serial/by-id/usb-nanovna.com_NanoVNA-H4_400-if00`. The configured SSH alias had an old address. The generator at `192.168.1.158` timed out on the last check.
