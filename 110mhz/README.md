# 110.7 MHz first IF band-pass filter

**Bench decision, January 1, 2027.** Leave the filter sealed at its present alignment and proceed to the second mixer and LO. The peak is 50 kHz above target and the passband accommodates the widest 300 kHz resolution filter. Insertion loss is about 3 dB higher than expected. **Image rejection remains below the 80 dB goal in the bench tests.** Repeat the [image test in the completed analyzer](#5-measure-the-image-rejection) before deciding whether to reopen the box.

This hand-wired filter follows [Kanga’s drawing](https://kangaus.com/documentation/New%20SA/110_MHz_BPF_Sch.pdf) and [Hayward’s shielded three-resonator design](../literature/VHF-LC-Bandpass-Filter.pdf). The empty PCB file is intentional. The 100 MHz second LO and 10.7 MHz resolution filters put the desired first IF at **110.7 MHz** and its image at **89.3 MHz**. The original QST instrument used 110 and 90 MHz.

## Bench results

| Quantity | As found | Final alignment | [ngspice](SIMULATION.md) |
|---|---:|---:|---:|
| Peak frequency | 110.65 MHz | 110.75 MHz | 110.70 MHz |
| Insertion loss at 110.7 MHz | 7.89 dB | 7.94 dB | 4.85 dB |
| 3 dB bandwidth | 1.44 MHz | 1.51 MHz | 1.84 MHz |
| Input return loss at 110.7 MHz | — | 5.85 dB | 28.54 dB |
| Image rejection relative to 110.7 MHz | ~67 dB | 65.5 dB | 74.7 dB |

![Transmission before and after alignment and final input reflection, compared with the nominal circuit model. The vertical line marks 110.7 MHz.](measurement/response.png)

The final peak loss was 7.90 dB. The interpolated 3 dB points were 110.20 and 111.72 MHz. The lower shoulder shifted from 108.6 to 108.8 MHz. The trimmers changed the shape but produced little net improvement in transmission. At 110.7 MHz the final input reflected about 26% of incident power (VSWR 3.08:1).

[Hayward and White, August 1998 QST, pp. 40–42](../literature/QST_Aug_1998.pdf) specified at least 80 dB of image rejection and reported 90 dB with their original triple-tuned filter. Hayward’s [later comparison](../literature/VHF-LC-Bandpass-Filter.pdf) reports about 5 dB loss and 2 MHz bandwidth for the first two shielded builds. The third, with glass piston trimmers like these, had the lowest loss. The return-loss figure in the table comes from the model. Even the nominal model falls about 5 dB short of the QST rejection goal at this frequency pair.

### Alignment and enclosure

The NanoVNA-H4 ran [DiSlord 1.2.46](https://github.com/DiSlord/NanoVNA-D/releases/tag/v1.2.46), the latest release checked on the test date. No firmware change was needed. CH0 drove J601 and J602 fed CH1. The [initial sweep](measurement/h4-as-found-2027-01-01.csv) used three captures per setting and a [cable-through reference](measurement/h4-through-2027-01-01.csv). The wide scan covered 50–200 MHz.

For alignment, calibrate with open, short and load at the CH0 cable end, then through with the SMA barrel. Keep the cables and adapters in place. Display S11 and S21 at 5 dB/div, 105.7–115.7 MHz, 201 points, with the marker fixed at 110.7 MHz. The joined cables read within 0.006 dB of zero after calibration. This checks repeatability with that through connection.

| Calibrated measurement at 110.7 MHz | Return loss at driven end | Insertion loss |
|---|---:|---:|
| [Forward, before fine adjustment](measurement/h4-forward-calibrated-2027-01-01.csv) | 3.42 dB | 8.44 dB |
| [Reversed at the filter, same settings](measurement/h4-reverse-calibrated-2027-01-01.csv) | 6.22 dB | 8.52 dB |
| [Final, forward](measurement/h4-alignment-2027-01-01.csv) | 5.85 dB | 7.94 dB |

Each calibrated trace is the median of five readings at each frequency. Range columns give maximum minus minimum. The reverse reading describes the output match before the final adjustments.

- C604 clockwise and a small clockwise correction to C602 brought the peak back to the marker. Adjusting C606 for deeper S11 sometimes reduced S21. The best observed loss was 7.87 dB, within 0.07 dB of the restored setting. Favor transmission at the marker and withdraw the metal adjustment tool before reading.
- The lid is soldered around the outside with a gap along one edge. It is unsoldered at the internal partitions. A rubber-padded clamp on the loose edge made no visible difference. The lid stayed in place throughout.
- Fits to both traces using different trimmer values, coupling capacitances and coil Q gave inconsistent estimates when the frequency range changed. The measurements do not isolate a single cause. The coupling wires were never moved.

### Image rejection

Subtract passband loss from image attenuation. The 89.3 MHz image falls outside the alignment calibration. For this test we disabled correction, averaged the complex readings at each frequency, and subtracted the stored through response at that frequency. The 110.7 MHz readings bracketed each set of 18 image readings.

| [Spot measurements](measurement/h4-image-aligned-2027-01-01.csv) | Loss at 110.7 MHz | Loss at 89.3 MHz | Rejection |
|---|---:|---:|---:|
| H4, 1 kHz receiver bandwidth | 7.93 dB | 73.13 dB | 65.20 dB |
| H4, 100 Hz receiver bandwidth | 7.93 dB | 73.40 dB | **65.47 dB** |
| Hayward AD8307 substitution, repeat | 10.47 dB | 62.55 dB | 52.08 dB apparent |

At 100 Hz bandwidth the raw image reading was −74.86 dB at −133.6°. With CH0 still driving the filter and the CH1 cable terminated in 50 Ω, [leakage](measurement/h4-isolation-2027-01-01.csv) measured −86.10 dB at −127.1°. The separation was only 11.24 dB. Vector subtraction gives about **68.2 dB** rejection if leakage remained unchanged when disconnected. Use 65.5 dB as the measured result and treat 68.2 dB as a sensitivity check. Neither establishes the finished analyzer’s rejection.

<details>
<summary>Independent detector check with the Hayward meter and step attenuator</summary>

The Siglent SDG1032X tops out at 30 MHz, so the H4 supplied both CW frequencies. The Hayward meter replaced CH1. A DVM read the meter’s DC output. At each frequency we replaced the filter with the KT3-2N-90/1S and interpolated between the two nearest readings. Keep IN toward the source and OUT toward the meter.

| Frequency | Filter | Lower step | Upper step | Equivalent dial setting |
|---|---:|---:|---:|---:|
| 110.7 MHz | 4.550 V | 10 dB, 4.576 V | 11 dB, 4.521 V | 10.47 dB |
| 89.3 MHz, initial | 0.979 V | 62 dB, 0.999 V | 63 dB, 0.946 V | 62.38 dB |
| 89.3 MHz, orientation confirmed | 0.964 V | 62 dB, 0.990 V | 63 dB, 0.943 V | 62.55 dB |

The meter read 0.647 V with its input terminated and 0.653 V with the cable terminated and source running. External pickup appears small. The broadband detector also responds to unwanted source components. Harmonics remain unverified, and the attenuator’s absolute insertion loss and adapter losses were never calibrated. The discrepancy remains unresolved. Give the frequency-selective H4 result more weight.

</details>

## Construction and alignment reference

The hand-wound air-core coils and adjustable capacitors allow low-loss tuning over a narrow band. The model assumes 300 nH, unloaded Q of 200 and only 0.092 pF coupling per section. At this scale stray capacitance and coil proximity matter. The partitions limit unwanted coupling. [Hayward’s wire capacitor notes](../literature/wirecap.pdf) explain how to adjust wire overlap and spacing, then retune for bandwidth and loss. His [analyzer updates](../literature/SA_Oct08.pdf) discuss the combined effects of electric and magnetic coupling.

For a new build or a future repair, use the checks below before sealing the lid.

## 1. Look inside

- **Shields:** there is a wall between each pair of sections, soldered to the base along its length.
- **Coils:** L601 to L603 each have 11 turns of #18 wire, wound in the threads of a 1/4-20 screw. They are rigid and don't touch anything.
- **Coupling wires:** C603 and C605 are short insulated wires. Each starts at the trimmer end of an end coil, goes through a hole in the shield and ends near L602 without touching it.
- **Grounds:** leads to ground are short, especially on the trimmers and on L602.

## 2. Check with a meter

Disconnect both cables.

| Measure between | Expected |
|---|---|
| J601 center and J602 center | Open circuit |
| J601 center and ground | Open circuit |
| J602 center and ground | Open circuit |
| J601 center and the ungrounded side of C602 | Near 0 Ω |
| J602 center and the ungrounded side of C606 | Near 0 Ω |
| Ungrounded side of C604 and ground | Near 0 Ω, through L602 |

## 3. The trimmers

C602, C604 and C606 are **glass piston trimmers**, the type Hayward used in his best filter. They take several turns to cover their range, which makes the filter easy to set.

- Turn them gently, and stop when you feel the end of the travel. Forcing the screw can crack the glass or damage the thread.
- Look for cracked glass and loose solder joints.
- The design needs about 7 pF at each trimmer, including stray capacitance.
- A metal screwdriver can shift the tuning, so use a non-metallic tool if it fits. Otherwise, take the tool away before each reading.

## 4. Align it

You need a 50 Ω signal source at 110.7 MHz and a 50 Ω detector, such as a power meter or a spectrum analyzer. A tracking generator makes this much easier.

1. Measure the source level without the filter.
2. Connect the filter and set the source to **110.7 MHz**.
3. Adjust C602, C604 and C606 for the highest output. Repeat until there is no more improvement.
4. Check that no trimmer is at the end of its travel. The output should rise to a peak and then fall as you keep turning the same way. If it is still rising when the screw reaches its end, adjust that coil: spread its turns slightly if the trimmer is at minimum capacitance, or squeeze them if it is at maximum.
5. Sweep from **50 to 200 MHz**. There should be one main peak, at 110.7 MHz.
6. Measure the loss and the 3 dB bandwidth.
7. Fit the lid so that it makes good contact all the way round, then peak the trimmers again. If they can't be reached with the lid on, drill small access holes.

### If the result is wrong

| Symptom | Likely cause | Try |
|---|---|---|
| Two or three peaks, or bandwidth well over 2 MHz | Too much coupling | Shorten the coupling wires or move them away from L602 |
| High loss and narrow bandwidth | Too little coupling | Lengthen the coupling wires or move them closer to L602 |
| High loss with normal bandwidth | Lossy parts or a poor joint | Check solder joints, trimmers and grounds |
| Response changes when the lid is touched | Poor lid contact | Solder or clamp the lid all the way round |
| Poor rejection away from the peak | Leakage around the sections | Check the shield joints and the lid |

Change both coupling wires by the same small amount, then align again.

## 5. Measure the image rejection

Do this with the finished analyzer. The image appears 21.4 MHz above the real signal.

1. Apply a 40 MHz signal and set the analyzer so it reaches the reference level.
2. Leave the analyzer tuning alone and move the generator to **61.4 MHz** at the same level.
3. Raise the generator level or remove attenuation if you need more range, and allow for the change.
4. The drop in the displayed signal is the image rejection. Aim for at least 80 dB.
