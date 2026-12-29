# 15 V supply Rev 0.0: board corrections

These corrections are for the manufactured **Rev 0.0** 15 V supply board (PCB file dated 2022-06-15). They bring it into line with the corrected schematic (`15v-supply.kicad_sch`, Rev 1.1).

| # | Correction | Why |
|---|---|---|
| 1 | Fit D901 to D904 with the band **opposite** the printed "K" | All four diodes are marked backwards |
| 2 | Mount U901 and U902 with the **metal tab up** | Mounted tab down, pins 1 and 3 are swapped |
| 3 | Label the connectors and regulators | The board does not identify them |

> **Warning:** do not apply power if the diodes were fitted as printed. Both supplies come out reversed, and the large input capacitors C910 and C911 can vent or burst.

![Component side of the Rev 0.0 board with the corrections marked](rev0.0-rework.png)

All directions are for the **component side, with the board text upright and the connectors at the top**.

## Built board status

**Working as designed, 2026-12-29.** Our built board gives +15 V and -15 V at J902.

It first had no +15 V at J902, although U901 had +23.1 V at its input and +15 V at its output. If yours does the same, look for an open joint or track between U901 and J902 before replacing U901.

## Check which board you have

Some later design files also say "Rev 0.0" but have a different fault, so test the board itself. With power off, measure from the **square** pad of D901 (beside the "K"):

| Near 0 Ω to | Your board |
|---|---|
| J901 top terminal | The manufactured Rev 0.0. Use this page. |
| U901 square pad | A later design. See [Later boards](#later-boards). |

## Before you start

- Disconnect the transformer from the mains.
- Discharge C902, C903, C910 and C911 through a resistor of about 1 kΩ, 1 W. Confirm near 0 V on each with a meter. They store enough energy to burn or to damage parts.

## 1. Turn the diodes around

Fit D901, D902, D903 and D904 (1N5060) with the band at the **round** pad, away from the "K" mark. No track cuts or jumpers are needed.

If the board has already been powered with the diodes as printed:

- Replace C910 and C911.
- Test or replace U901, U902, C902, C903, C904 and C905.

## 2. Mount the regulators tab up

| Position | Part | Left pin (square pad) | Middle pin | Right pin |
|---|---|---|---|---|
| U901 (upper) | 7815 | +input | Common | +15 V |
| U902 (lower) | 7915 | Common | -input | -15 V |

The printed side of each regulator faces the board and the metal tab faces up. If one is already fitted tab down, remove it and refit it.

The U902 tab is connected to its input, at about -20 V. Insulate the tab and its screw from any shared heat sink and from the chassis. The board also has ground copper around the mounting hole under the solder mask, so use an insulated or nylon screw there.

## 3. Label the board

| Terminal | J901 (transformer) | J902 (output) |
|---|---|---|
| Top | Winding end | **-15 V** |
| Middle | Center tap | Common |
| Bottom | Winding end | **+15 V** |

Also mark U901 "7815" and U902 "7915".

The time base rev 0.2 board has its power labels swapped. See [its corrections](../timebase/README.md) before connecting the two.

## Checks with power off

Use the meter's diode range with the transformer disconnected from J901. Let each reading settle while the capacitors charge.

| Red probe | Black probe | Expected |
|---|---|---|
| J901 top, then bottom | U901 left pin | About 0.5 to 0.7 V |
| U901 left pin | J901 top, then bottom | Open |
| U902 middle pin | J901 top, then bottom | About 0.5 to 0.7 V |
| J901 top, then bottom | U902 middle pin | Open |

Then confirm there is no short from either output to common at J902.

## Checks with power on

> **Warning:** the transformer primary is at mains voltage. Fuse it, cover the connections and keep clear while it is live.

Test with nothing connected to J902. Measure from common (J902 middle). Switch off at once if a polarity is wrong or anything gets hot.

| Point | Expected |
|---|---|
| U901 left pin | About +20 to +25 V |
| U902 middle pin | About -20 to -25 V |
| J902 bottom | +14.4 to +15.6 V |
| J902 top | -14.4 to -15.6 V |

Discharge the capacitors again before doing any more work.

## Later boards

PCB files from 2022-07-16 up to Rev 1.0 have the diodes marked correctly, so fit them **as printed**. In those files, D902 connects to the wrong transformer lead:

1. Lift the D902 lead at the "K" end from its pad.
2. Sleeve it and connect it to the J901 top terminal. Do not turn the diode around.

The regulators must be mounted tab up on these boards too. Rev 1.1 corrects D902 and adds the missing labels.
