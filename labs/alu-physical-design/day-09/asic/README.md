# ALU 4-bit · Area and setup estimate

- Liberty source: https://raw.githubusercontent.com/The-OpenROAD-Project/OpenROAD-flow-scripts/122fe36e0a435d654791eea9ac736360b24ab3b3/flow/platforms/nangate45/lib/NangateOpenCellLibrary_typical.lib
- SHA-256: `8d540a4d4cf6d09d27c87ad067857a9c0c2eeb023ab7a56e058cd3113db4e9b1`.
- Typical Nangate45, 1.10 V, 25 °C. Research library. Area here is sum of the X1 cell areas.
- Technology treatment: each Yosys generic Boolean primitive is translated one-for-one to a corresponding Nangate45 X1 cell. A synchronous reset flop is modeled by one 2-to-1 mux plus a DFF. No ABC remapping is used.
- Compute maximum register-to-register combinational paths at a fixed input slew of 0.02 ns and fixed output capacitance of 2.0 fF for every timing arc, using the larger rise/fall value, bilinearly interpolated. Setup lookup uses the same 0.02 ns for clock and data slew. Add clock-to-Q and setup; synchronous reset is held inactive during normal data timing.
- The sweep subtracts this estimate from each requested clock period. It does not modify the netlist, propagate slew, calculate fanout or wires, estimate hold/IO/clock-tree delays, or place and route the cells. It is an educational pre-layout model, separate from sign-off STA.

| Architecture | Cell area (µm²) | Estimated minimum period (ns) |
|---|---:|---:|
| Ripple carry | 217.056 | 0.99564 |
| Carry lookahead | 226.632 | 0.91224 |

Inspect `results.json` for the path and clock sweep. Reproduce with the pinned Liberty file, the provided netlist JSON and `timing9.py`.
