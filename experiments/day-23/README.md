# Wafer Sort · 26 December 2026

[Explore Wafer Sort](https://thinh-2149.github.io/semiconductor-labs/experiments/day-23/)

- [Rim](https://thinh-2149.github.io/semiconductor-labs/experiments/day-23/edge_mask/) · [Center rule](labs/edge_mask/)
- [Step & repeat](https://thinh-2149.github.io/semiconductor-labs/experiments/day-23/reticle_map/) · [Reticle address](labs/reticle_map/)
- [Switchback](https://thinh-2149.github.io/semiconductor-labs/experiments/day-23/probe_path/) · [Probe coordinates](labs/probe_path/)
- [Contact](https://thinh-2149.github.io/semiconductor-labs/experiments/day-23/site_enable/) · [Parallel probe mask](labs/site_enable/)
- [Chutes](https://thinh-2149.github.io/semiconductor-labs/experiments/day-23/speed_bin/) · [Speed grading](labs/speed_bin/)
- [Safe zone](https://thinh-2149.github.io/semiconductor-labs/experiments/day-23/guard_band/) · [Guard band](labs/guard_band/)
- [Hotspot](https://thinh-2149.github.io/semiconductor-labs/experiments/day-23/cluster_vote/) · [Cluster detector](labs/cluster_vote/)
- [Fault ribbon](https://thinh-2149.github.io/semiconductor-labs/experiments/day-23/row_burst/) · [Row streak](labs/row_burst/)
- [Balance](https://thinh-2149.github.io/semiconductor-labs/experiments/day-23/yield_monitor/) · [Running yield](labs/yield_monitor/)
- [Stop line](https://thinh-2149.github.io/semiconductor-labs/experiments/day-23/trip_latch/) · [Fail-stop controller](labs/trip_latch/)

Run python3 build.py to generate and verify all eleven approved pages. Open deliverables/Day-23-Wafer-Sort.html locally. Tap the wafer to inspect any visible die in Hotspot, or pick a lab by name. Each labs folder includes a standalone index.html, a paired demo link, and its own downloadable RTL. Controls replay captured post-clock values. Changing a parameter keeps the current address in a new precomputed run.

## Test model

Ten independent synchronous blocks share a synthetic 16 × 16 frame. The circular home view clips a square map. Only Rim and Contact perform radius checks. The other experiments keep the full square grid, including the corners. The passing count is 190/256 for this generated frame. It is not a measurement of manufacturing yield. These studies do not model an entire tester, PDK, physical probe dynamics, routing timing or FPGA implementation.

The clocked interface accepts one sample per cycle after a synchronous reset. Row-major inputs use x = index mod 16, y = floor(index / 16). A 256-site frame is the supported operating interval between resets. Probe path reinterprets the address as a visit number. The configuration remains fixed until the following reset. The eight Hotspot bits run from top left to bottom right, omitting the center, with bit zero at top left. The synthetic sample field is interpreted independently as a delay in Chutes or a code in Safe zone. Decision thresholds are illustrative.

## Reproduction

Use Python 3.10+, Icarus Verilog and Yosys on PATH. Run python run.py in a separate copy, followed by python build.py. The runner checks committed RTL and benches, then generates vectors and evidence. CI saves these files in the day-23 verification artifact. For manual edits, use the existing vectors and the per-lab README. Generic synthesis uses synth -noabc and check -assert. For browser tests install playwright-core, set CHROME to the browser executable and run node browser.cjs.

Each of three settings gets five 256-site frames with a reset before each frame. They include a structured defect pattern, all-good, all-bad and two seeded random maps. The two constant defect frames independently sweep every 8-bit ring mask and sample code. The Python reference supplies expected values for every vector. The bench stops at the first disagreement and Python compares all logged results again.

- vectors.txt records the inputs followed by the three expected outputs.
- actual.csv contains zero-based clock index, u, v and flag, without a header.
- sim.log and synth.log record simulation and structural checks.
- data.json stores sample, bad, ring, u, v and flag per displayed position.
- browser.log records tests at 390 and 1366 CSS pixels and standalone downloads.
