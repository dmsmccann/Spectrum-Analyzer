# Simulating the 2 dB per division board

The Rev 2 schematic is ready to simulate in KiCad. It sweeps the log amp voltage and plots the oscilloscope voltage.

## Run it

1. Open `2db-div/2db-div.kicad_pro`, then the schematic.
2. Choose **Inspect > Simulator**. The saved workbook opens with one DC sweep.
3. Run it. V1001, which stands in for the IF and log amp, sweeps from 0 to 10 V.

`V(/In)` is the board input after the log gain pot. `V(/Out)` is the oscilloscope signal.

## Change it

Edit `Sim.Params` on these parts:

| Part | Setting |
|---|---|
| R1006, R1012, R2 | `SET`, 0 to 1 |
| SW1001 | `POS=1` for 2 dB, `POS=3` for 10 dB |
| SW1002 | `POS=1` for 3.3 µF, `POS=2` for off, `POS=3` for 0.1 µF |

SW1002 has no effect on a DC sweep.

## Results

| | Result |
|---|---|
| Gain at 2 dB | 5.0 |
| Output at 10 dB | Same as the input |
| Lowest output at 2 dB | About -0.6 V |
| Input that gives 4 V out (top of screen), over most of R1006's travel | 4.4 V down to 0.9 V |
| Change in that input over R1012's full travel | 0.3 V |

## Limits

- The op amp model is Texas Instruments' MC1458 model. It gives typical behavior, not worst case.
- The pots and switches are ideal.
