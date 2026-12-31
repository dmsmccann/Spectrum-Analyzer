# Agent guide: board review and correction

How to review and correct one board in this repo. The process comes from the time base board (finished 2026-12-26 as Rev 1.1), which is the worked example: see `timebase/`.

Goal for each board:

1. The standalone schematic matches the Kanga US schematic, apart from deliberate differences.
2. The PCB matches the schematic, with ERC and DRC at 0 violations.
3. A README explains how to correct boards already manufactured, if they need it.
4. The matching sheet in `hierarchical-schematic/` agrees with the standalone schematic.

Do one board at a time.

## Bench equipment

The user's bench supply has no current readout or adjustable current limit. Plan power-up checks around the available DVM and oscilloscope. Do not ask the user to set a current limit or read current from the supply. When current matters, use a suitable alternative such as measuring the voltage drop across a known series resistor.

## Working rules

- **KiCad must be closed before you edit.** Check for `*.lck` files and running KiCad processes. If it is open, ask the user to save and close it.
- **Review first, edit when asked.** Report findings and get a go-ahead before changing design files.
- **Work on a scratch copy.** Verify it, confirm the project file has not changed since you copied it, then copy the result back. Keep a backup of the original.
- **Recheck after every edit, including the user's.** The user often edits in KiCad between requests.
- **Do not hide problems.** Never clear a warning by lowering its severity or excluding it.
- **Do not commit or push unless asked.** The repo often has unrelated uncommitted changes.
- **Say what you could not check.** Design files are not proof of what is on a physical board.

## Sources

Use them in this order:

1. **Kanga US drawings:** <https://kangaus.com/documentation/New%20SA/>
2. **QST, August and September 1998:** the original article, in `literature/`.
3. **Hayward's corrections:** `literature/Early SA Updates 10june00.pdf` and `literature/SA_Oct08.pdf`. Always check these, because the QST figures contain errors. For example, Figure 2 shows +15 V grounded.

| Board | Standalone project | Hierarchical sheet | Kanga schematic |
|---|---|---|---|
| Time base (done) | `timebase/timebase/` | `Timebase` | `Timebase_SCH.pdf` |
| VCO and 1st mixer (done) | `vco-1stmixer/vco-1stmixer/` | `vco-1stmixer` | `VCO_SCH.pdf` |
| 2nd mixer and 2nd LO (done) | `2ndmixer-2ndlo/2ndmixer-2ndlo/` | `2ndmixer-2ndlo` | `Second_LO_SCH.pdf` |
| IF and log amp (done) | `if-and-log-amp/if-and-log-amp/` | `if_log_amplifier` | `IF_LOG_AMP_Sch.pdf` |
| Resolution filters (done) | `resolution-filters/resolution-filters/` | `Resolution Filters` | `RES_BW_FIL_Sch.pdf` |
| 70 MHz low-pass (done) | `70mhz-lpf/70mhz-lpf/` | `70mhz-lpfilter` | `70_MHZ_LPF_Sch.pdf` |
| 110.7 MHz filter (done) | `110mhz/` (built ugly-style; no PCB, and its PCB file is empty on purpose) | `110_7mhz-filter` | `110_MHz_BPF_Sch.pdf` |
| 15 V supply (done) | `15v-supply/` | `15v-power-supply` | None in that folder |
| 2 dB divider (done) | `2db-div/2db-div/` | `2db-div` | None; see `literature/2db-div-schematic.pdf` |

Two projects are not analyzer boards and have no hierarchical sheet:

- **`7mhz-crystal-oscillator/` (done):** Hayward's calibration oscillator, from the last page of `literature/SA_Oct08.pdf`. It was built ugly-style, so its PCB file is empty on purpose.
- **`system-model/`:** a simplified simulation of the whole analyzer. It carries frequencies and levels as numbers, and most of its figures come from the board simulations. If a change to a board alters its gain, loss or tuning, check whether the matching block needs updating.

The Kanga folder also has PCB drawings (`*_PCB.pdf`) for several boards, a block diagram and construction notes. Only the time base drawing has been compared so far.

`if-and-log-amp/` also holds an older `6-22-if-and-log-amp` project (Rev 0.0). It is not the current one.

## Tools

- **KiCad CLI:** `C:\Program Files\KiCad\10.0\bin\kicad-cli.exe`, for netlists, ERC, DRC, PDFs and renders.
- **KiCad Python:** `python.exe` in the same folder, for `pcbnew` and for loading `ngspice.dll`.
- **KiCad libraries:** `C:\kicad\kicad-footprints` and `C:\kicad\kicad-symbols`, not the KiCad install folder.

Useful commands:

```
kicad-cli sch export netlist -o out.net board.kicad_sch
kicad-cli sch export netlist --format spice -o out.cir board.kicad_sch
kicad-cli sch erc -o erc.txt board.kicad_sch
kicad-cli pcb drc --schematic-parity -o drc.txt board.kicad_pcb
kicad-cli pcb render --side top -o top.png board.kicad_pcb
```

`--schematic-parity` matters: without it, DRC does not compare the PCB with the schematic.

## Process

### 1. Compare the schematic with Kanga

1. Export the netlist and list each net with its pins. Compare from that list, not only from the drawing.
2. Render the Kanga PDF large enough to read every value and pin number.
3. Check every connection, value, diode direction, electrolytic polarity and op amp pin.
4. Check supply and decoupling paths separately. They are easy to miss: on the time base, R428 was fed from after R404 instead of from +15 V.
5. Check parts lists and spreadsheets against the schematic. The resolution filter lists had 10.0 MHz capacitor values and the wrong crystal filter. This analyzer's IF is 10.7 MHz.
6. Check each transistor's power, voltage and current against its data sheet, and check for DC on connections between boards. Kanga's drawing can be wrong: on the 2nd mixer it shows a 2N5179 at 3 times its power rating and omits the output capacitor that QST has.
7. Sort the differences into **errors** and **harmless differences**, such as swapped reference numbers, reversed pot pin numbering or an allowed alternative value.
8. Compare the hierarchical sheet too. It can have different errors.

### 2. Correct the schematic

1. Make or check the correction, then export the netlist again and compare it with the earlier one. Only the intended nets should differ.
2. Look at the rendered page. A label placed on the wrong wire can move a second pin, as happened with U402 pin 8.
3. On a single-sheet schematic, use local labels instead of global labels. This adds a `/` to net names, so update the PCB nets and simulator plots to match.
4. Use `Mechanical:MountingHole` for plain mounting holes. `MountingHole_Pad` has a pin and causes a mismatch with an unplated hole.
5. Set the date and revision (see Revisions).

### 3. Write the rework README for manufactured boards

1. **Find out what was actually manufactured.** Ask the user, and check Gerbers, git history and the Downloads folder. A download from a board house may have a random name. The time base boards were rev 0.2, not the Rev 1.0 in git, and the two had different faults.
2. Compare every pad on that PCB file with the corrected schematic.
3. Compare the silkscreen with the nets: power labels, polarity marks, pin 1 marks and connector names. On the time base, the +15 and -15 labels were swapped.
4. Write `README.md` in the board's top folder, using `timebase/README.md` as the pattern:
   - which revision it covers and how to recognize it
   - safety-critical faults first
   - each fix by component and lead position, preferring a lifted lead and jumper to a track cut
   - a marked-up board picture, drawn from real pad coordinates
   - checks with power off, then with power on
5. View the finished picture and confirm that each marker is on the right pad.

### 4. Check the simulation

Do this for boards that have simulation settings.

1. Export the SPICE netlist and run it. A netlist that exports can still fail to run.
2. Check that each model field points to a real library and model, and that symbol pins match the model's pin names and order.
3. Run it in the compatibility mode set in the project. The time base needs PSpice/LTspice mode; its pot models give nonsense in plain ngspice mode.
4. Compare the waveforms with the article or Kanga's description.
5. Keep power sources used only for simulation off the board (**Exclude from board**).

### 5. Correct the PCB

1. Update the nets and footprint fields from the schematic.
2. Reroute what changed, reusing existing track where possible.
3. Refill all zones. Stale fills cause false clearance errors.
4. Update footprints that differ from the library. First compare pad positions, sizes and drills. Afterwards, restore reference text and silkscreen marks to where the user had them.
5. Tie isolated ground islands to the main ground with a via.
6. Update the silkscreen revision and the title block.
7. Confirm 0 ERC violations, 0 DRC violations, 0 unconnected items and 0 parity issues. Then compare every pad with the schematic and look at a render.

### 6. Update the hierarchical sheet

Build the sheet from the corrected standalone schematic, and change only what the hierarchy needs:

- Keep the sheet file's own UUID, and set every symbol instance to the parent project's name and sheet path.
- Use hierarchical labels that match the parent sheet's pins. Trace each one to its destination in the full netlist: the time base outputs were swapped.
- Rename the supply rails to `+15 Regulated` and `-15 Regulated`.
- Leave out simulation sources and simulation commands. Point model paths at the standalone project's folder.
- Check for duplicate reference numbers, including `#PWR` and `#FLG`, across all sheets.
- Remove duplicate power flags.
- Add the board's footprint library to `hierarchical-schematic/fp-lib-table` if it is missing.
- Keep the existing design credits.

Then confirm that:

- the board's parts and connections match the standalone schematic
- parts and connections on every other sheet are unchanged
- the sheet has 0 ERC violations

As of 2026-12-29 every board is done and the full project has 0 ERC violations. Later changes should keep it at 0.

### 7. Hand over

Tell the user what changed, what was checked, what remains and what they must do, such as generating new Gerbers. Mention anything that affects boards already built.

## Revisions

- Use the same revision and date in the schematic title block, the PCB title block and the hierarchical sheet. Use the same revision on the PCB silkscreen.
- Choose a number higher than any used so far on the schematic, the PCB silkscreen or a manufactured board. These often disagree: the VCO board's schematic said rev 0 while its silkscreen said Rev. 2.
- Use the date of the change.

## Techniques

**List nets and pins from a KiCad netlist** (the basis for most checks):

```python
import re, sys
text = open(sys.argv[1], encoding="utf8").read()
for net in re.split(r"\(net\s", text.split("(nets", 1)[1])[1:]:
    name = re.search(r'\(name "([^"]*)"', net)[1]
    pins = re.findall(r'\(ref "([^"]*)"\)\s*\(pin "([^"]*)"\)', net)
    print(name, ":", " ".join(f"{ref}.{pin}" for ref, pin in sorted(pins)))
```

**Compare connections, not net names.** Net names change with labels and KiCad versions. Treat each net as a set of pins and compare the sets.

**Compare a PCB with a schematic** by loading the board with `pcbnew` and reading `pad.GetNetname()` for every pad. Report schematic nets that are split on the board, and board nets that join separate schematic nets.

**Saving a board from `pcbnew` Python can strip the design rules from the `.kicad_pro` file.** Restore the original project file before running DRC, and never copy the stripped one back.

**Edit KiCad files as text with care.** Keep the line endings, match whole parenthesized blocks and check the number of replacements before saving.

**Exported part order can vary.** Sort SPICE netlists before comparing them.
