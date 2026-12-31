# Time Base rev 0.2 — board corrections and bench results

These corrections are for the manufactured **rev 0.2** time base board (PCB file dated 2022-05-29). They bring it into line with the corrected schematic (`timebase/timebase.kicad_sch`) and the [Kanga US time base schematic](https://kangaus.com/documentation/New%20SA/Timebase_SCH.pdf).

The revision is not printed on the board. You can recognize rev 0.2 by its barrel-style power jacks (J402 and J404) and the "Scope X Input" and "VCO Control" labels beside J9 and J8.

| # | Correction | Why |
|---|---|---|
| 1 | Relabel the power jacks | The +15 and -15 markings are swapped |
| 2 | Move the R428 input to +15 V | It is wired after R404 instead of before it |
| 3 | Add D407 (1N4148) across R426 | The diode was left off the board |

> **Warning:** do not connect power using the printed labels. Reversed supplies can destroy the op amps and electrolytic capacitors.

![Component side of the rev 0.2 board with the three corrections marked](rev0.2-rework.png)

All directions are for the **component side, with the power jacks on the left**. Left and right swap when you turn the board over.

## You need

- One 1N4148 diode
- Insulated hookup wire
- Sleeving for the diode leads and the lifted resistor lead
- A permanent marker or labels

Disconnect both supplies and let the capacitors discharge before starting.

## 1. Relabel the power jacks

| Jack | Printed label | Actual connection |
|---|---|---|
| J404 (upper) | +15 | **-15 V** |
| J402 (lower) | -15 | **+15 V** |

**Check:** pin 1 is the left-hand slot of each jack. J402 pin 1 should read near 0 Ω to the left end of R404. J404 pin 1 should not.

**Fix:** cover or correct both labels. No wiring change is needed.

## 2. Move the R428 input to +15 V

R428 (22 Ω) feeds U403, which drives the VCO tuning line. It should connect directly to +15 V so U403 has its own supply filter. On rev 0.2 it shares R404 with the sweep generator.

| | Supply path to U403 pin 8 |
|---|---|
| Rev 0.2 | +15 V → R404 (100 Ω) → R428 (22 Ω) → U403 pin 8 |
| Corrected | +15 V → R428 (22 Ω) → U403 pin 8 |

R428 is the lower of the two vertical resistors to the left of J8.

**Fix:**

1. Unsolder the **lower lead of R428** and lift it clear of its pad. Leave the upper lead soldered.
2. Sleeve the lifted lead so it cannot touch the pad or nearby parts.
3. Run an insulated wire from the lifted lead to the **left end of R409** (2.2 kΩ), which is on +15 V.

Leave the empty pad unconnected. Do not move R404, or the pin 8 connections of U401 and U402.

## 3. Add D407

D407 stops the VCO tuning output from swinging more than about 0.6 V below ground. It connects across R426 (15 kΩ), the lowest of the three resistors just to the right of U403.

**Fix:** solder a 1N4148 across R426, with sleeving on its leads:

| D407 lead | Connect to | Same as |
|---|---|---|
| **Cathode (banded end)** | Left end of R426 | U403 pin 7 |
| **Anode** | Right end of R426 | U403 pin 6 |

It can instead go on the solder side, directly between U403 pins 6 and 7, with the **band at pin 7**.

## Test before applying power

Keep the supplies disconnected. If the ICs are socketed, remove them for these readings.

| Measure | Expected |
|---|---|
| J402 pin 1 to left end of R404 | Near 0 Ω |
| J402 pin 1 to lifted lead of R428 | Near 0 Ω |
| J402 pin 1 to U403 pin 8 | About 22 Ω (about 122 Ω means R428 has not been moved) |
| J402 pin 1 to U401 pin 8 and U402 pin 8 | About 100 Ω |
| Diode test: red on U403 pin 6, black on pin 7 | About 0.6 V |
| J402 pin 1 to ground, and J404 pin 1 to ground | Not a short |

## Test with power on

Refit the ICs. Connect **+15 V to J402 and -15 V to J404**. If possible, use a supply with a low current limit for the first power-up.

1. Check for about **+15 V** on U403 pin 8, and slightly less than +15 V on U401 pin 8 and U402 pin 8.
2. Check for about **-15 V** on U403 pin 4, and a slightly smaller negative voltage on U401 pin 4 and U402 pin 4.
3. Look at **J9** (scope X) with an oscilloscope. Expect a ramp from about -6 V to +6 V that drops sharply negative on each reset.
4. Look at **J8** (VCO control) while turning Span, Tune and Fine Tune. It should never go more than about 0.7 V below ground.

Connect the VCO only after J8 passes.

## Manufactured board compared with the simulation

The manufactured rev 0.2 board was measured **after the three corrections above**. No pre-rework waveform was recorded. After adjusting R420, the board swept at **22.62 Hz**, 1.9% faster than the model. At the center of the sweep, J8 was within **0.02 V** of the model. The rising ramp was linear with no visible clipping.

| Quantity | Reworked rev 0.2, R420 adjusted | Corrected schematic in ngspice |
|---|---:|---:|
| Sweep frequency | 22.62 Hz | 22.20 Hz |
| Sweep period | 44.21 ms | 45.05 ms |
| J9 peak | +6.20 V | +6.10 V |
| J9 minimum during reset | −14.00 V | −13.38 V |
| J8 at the rising J9 zero crossing | 6.09 V | 6.11 V |
| J8 minimum to maximum, including reset | 0.64 to 12.32 V | 0.75 to 12.00 V |
| J8 rise per volt of J9 | 0.880 V/V | 0.860 V/V |

![J9 and J8 waveforms aligned at the rising J9 zero crossing. The measured sweep resets slightly earlier than the simulation.](sweep-comparison.png)

The J9 forward sweep starts near −6 V. The brief dip to −14 V occurs during retrace. J8 stays positive throughout this capture. At a lower Tune setting, J8 reached −0.64 V, consistent with the clamp check above.

The table uses the Siglent's peak readings. The plot averages the 50 MS/s samples in 10 µs intervals, which smooths the narrow peaks at reset. For example, the plotted J8 maximum is 11.66 V. Both traces use elapsed time from the rising J9 zero crossing, so the difference in sweep period is visible.

### Setting maximum span

Turning R420 clockwise increased the ramp slope. The first measurement below was taken on the reworked board with Span at maximum, before adjusting R420. R424 stayed at its original setting.

| R420 setting | J8 rise as J9 goes from −5 to +5 V | Difference from model |
|---|---:|---:|
| Before adjustment | 7.70 V | −10.4% |
| After adjustment | 8.80 V | +2.4% |
| Simulation | 8.60 V | — |

![Straight-line fits of J8 against J9 before and after adjusting R420, with the simulated slope between the two measured slopes.](span-comparison.png)

The plot shows straight-line fits over the central ±5 V of J9, with each fitted center subtracted. Use this part of the ramp to compare span because the short reset transient affects peak-to-peak readings. These measurements cover the timebase output. Frequency coverage with the VCO connected remains to be measured.

### Test conditions and panel controls

- **Bench.** Siglent SDS1202X-E, direct BNC cables, 1×, DC coupling and 1 MΩ inputs. CH1 measured J9 and triggered on its rising zero crossing. CH2 measured J8 at 2 V/div. The final capture used 5 ms/div.
- **Panel.** Sweep Rate was approximately halfway and Span was fully counterclockwise. Tune was set by measuring −4.033 V on its wiper. Fine Tune was fully counterclockwise (−0.4 mV). Wiper readings were taken relative to C406 negative.
- **Model.** The [corrected schematic](timebase/timebase.kicad_sch) ran in ngspice with LTspice/PSpice compatibility and the [saved transient analysis](timebase/timebase.wbk) from 300 to 450 ms. The model used ±15 V, Sweep Rate 50%, Span, Tune and Fine Tune at model setting 0, Center 30% and Max Span 50%. The comparison uses the saved model as a reference. The physical controls were adjusted to match the output waveform, so their positions differ from the model settings.

| Control as wired during the test | Clockwise effect | Measured response |
|---|---|---|
| Tune (R3) | Lowers J8 | Moving the wiper from 0 to −4.033 V raised the sweep center from 0.46 to 6.57 V. The predicted rise was 6.05 V. |
| Fine Tune (R4) | Raises J8 | Moving the wiper from −0.4 mV to −15.42 V raised the center from 6.09 to 7.01 V. The predicted rise was 0.96 V. |
| Span (R5) | Narrows the sweep | Full clockwise gave about 0.08 V of J8 rise over the central 10 V of J9. Full counterclockwise gave maximum span. |

For clockwise increases on both tuning controls, disconnect power and swap the two outer wires on R3. For clockwise widening of the sweep, swap the two outer wires on R5 as well. Keep each center wire on its wiper. The plots show the original panel wiring.
