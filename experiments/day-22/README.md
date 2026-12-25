# Logic in Motion · 25 December 2026

[Open Logic in Motion](https://thinh-2149.github.io/semiconductor-labs/experiments/day-22/)

- [NAND2 · The stack](https://thinh-2149.github.io/semiconductor-labs/experiments/day-22/nand2/) · [Netlists](cells/nand2/)
- [NOR2 · Twin gates](https://thinh-2149.github.io/semiconductor-labs/experiments/day-22/nor2/) · [Netlists](cells/nor2/)
- [AOI21 · Side door](https://thinh-2149.github.io/semiconductor-labs/experiments/day-22/aoi21/) · [Netlists](cells/aoi21/)
- [OAI21 · Interlock](https://thinh-2149.github.io/semiconductor-labs/experiments/day-22/oai21/) · [Netlists](cells/oai21/)
- [AOI22 · Crossroads](https://thinh-2149.github.io/semiconductor-labs/experiments/day-22/aoi22/) · [Netlists](cells/aoi22/)
- [OAI22 · Switchyard](https://thinh-2149.github.io/semiconductor-labs/experiments/day-22/oai22/) · [Netlists](cells/oai22/)
- [XOR2 · Opposites](https://thinh-2149.github.io/semiconductor-labs/experiments/day-22/xor2/) · [Netlists](cells/xor2/)
- [XNOR2 · Echo](https://thinh-2149.github.io/semiconductor-labs/experiments/day-22/xnor2/) · [Netlists](cells/xnor2/)
- [MAJ3 · The council](https://thinh-2149.github.io/semiconductor-labs/experiments/day-22/maj3/) · [Netlists](cells/maj3/)
- [PAR3 · Odd orbit](https://thinh-2149.github.io/semiconductor-labs/experiments/day-22/par3/) · [Netlists](cells/par3/)

Run python3 build.py to generate and verify all 11 approved HTML files. Open deliverables/Day-22-Logic-in-Motion.html offline. Each of the ten subfolders under cells also contains a standalone index.html with partner navigation. Pick a load, flip inputs, or select a destination in the truth table. The .cir button downloads the entire sweep for the selected load.

## What is measured

These educational CMOS networks use separate level-1 NMOS and PMOS models, 1.8 V supply, 0.18 µm gate length, 1/2 µm NMOS/PMOS widths respectively, and 2 fF per internal node. No extracted parasitics, characterized foundry models, silicon measurements or process corners are included. The scenes are conceptual logic controls. The netlists specify the physical connections used in simulation.

Each input combination appears once per load in a cyclic reflected Gray sequence. The previous word is fixed by the sweep. Flipping a control selects a recorded destination, so the trace starts from its recorded predecessor. Each step lasts 3 ns with a 60 ps input ramp. The plotted trace spans −100 to 2700 ps around the start of the ramp. Readouts use linear interpolation on the original transient samples. Play is deliberately slowed. The right-hand output value in the panel is the final Boolean result, while the graph shows the instantaneous voltage.

Boolean references in run.py are evaluated independently of network generation. The checks require correct initial and settled rails within 90 mV, correct input levels, all input words, and both output directions per cell. Output delay uses the first appropriate 0.9 V crossing minus the measured input crossing at 30 ps. The 50% out button selects the nearest displayed 10 ps sample. Hold denotes an unchanged logical output and does not exclude glitches. Slowest selects the maximum measured delay for the chosen load in this sweep. The results do not cover every possible transition. For all 44 switching transitions the delay must increase from 8 to 32 to 80 fF.

## Evidence and reproduction

- After a simulation each load directory contains cell.cir, raw wave.txt in seconds and volts, sim.log and checks.csv. Wave columns follow time, Y, A, B and any additional inputs in order.
- With Python 3.10+ and ngspice on PATH, run python run.py in a fresh copy. Tested with ngspice 47. Run build.py on the committed snapshot. Run run.py separately to verify the committed decks and generate fresh traces in a second copy. CI stores these in the verification artifact because solver versions may differ in rounding. To try hand edits separately, run ngspice -n -b cell.cir inside a copied load folder.
- For Chrome verification install playwright-core and set CHROME to your Chrome executable, then run node browser.cjs. The checks exercise both 1366 and 390 CSS pixel widths, reduced motion at 390, all table rows and loads, bit buttons, pairing and ten standalone netlist downloads. See browser.log and checks.log for delivered results.
