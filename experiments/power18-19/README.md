# Power Path and Power Control · 21–22 December 2026

Open either HTML file in deliverables without a server. Each gallery contains ten separate interactive demos in five pairs. Filter by topic, select a scene, choose one of three profiles, and scrub the trace. The highlighted metric in Power Path describes the entire selected case. The labels below the trace show the current sample. In Power Control the values are registered outputs after the rising edge. Individual demo.html files open offline and link to their partners in the same day folder.

## [Day 18](https://thinh-2149.github.io/semiconductor-labs/experiments/day-18/)

- [Nửa chu kỳ](https://thinh-2149.github.io/semiconductor-labs/experiments/day-18/half-wave-store/) · [Source](day18/half-wave-store/)
- [Cầu bốn diode](https://thinh-2149.github.io/semiconductor-labs/experiments/day-18/diode-bridge/) · [Source](day18/diode-bridge/)
- [Nhớ đỉnh](https://thinh-2149.github.io/semiconductor-labs/experiments/day-18/peak-memory/) · [Source](day18/peak-memory/)
- [Bơm điện tích](https://thinh-2149.github.io/semiconductor-labs/experiments/day-18/greinacher/) · [Source](day18/greinacher/)
- [Đầu gối Zener](https://thinh-2149.github.io/semiconductor-labs/experiments/day-18/zener-knee/) · [Source](day18/zener-knee/)
- [Tầng nối tiếp BJT](https://thinh-2149.github.io/semiconductor-labs/experiments/day-18/pass-regulator/) · [Source](day18/pass-regulator/)
- [Dòng nạp ban đầu](https://thinh-2149.github.io/semiconductor-labs/experiments/day-18/pmos-inrush/) · [Source](day18/pmos-inrush/)
- [Giới hạn dòng BJT](https://thinh-2149.github.io/semiconductor-labs/experiments/day-18/bjt-fold-limit/) · [Source](day18/bjt-fold-limit/)
- [Cuộn cảm buck](https://thinh-2149.github.io/semiconductor-labs/experiments/day-18/buck-inductor/) · [Source](day18/buck-inductor/)
- [Xả năng lượng cuộn dây](https://thinh-2149.github.io/semiconductor-labs/experiments/day-18/flyback-decay/) · [Source](day18/flyback-decay/)

## [Day 19](https://thinh-2149.github.io/semiconductor-labs/experiments/day-19/)

- [Khởi động mềm](https://thinh-2149.github.io/semiconductor-labs/experiments/day-19/soft-ramp/) · [Source](day19/soft-ramp/)
- [Bám điện áp](https://thinh-2149.github.io/semiconductor-labs/experiments/day-19/rail-slew/) · [Source](day19/rail-slew/)
- [Khoảng chết](https://thinh-2149.github.io/semiconductor-labs/experiments/day-19/nonoverlap/) · [Source](day19/nonoverlap/)
- [Bốn pha lệch nhau](https://thinh-2149.github.io/semiconductor-labs/experiments/day-19/phase-bank/) · [Source](day19/phase-bank/)
- [Điều chế mật độ](https://thinh-2149.github.io/semiconductor-labs/experiments/day-19/density-mod/) · [Source](day19/density-mod/)
- [Bỏ xung theo tải](https://thinh-2149.github.io/semiconductor-labs/experiments/day-19/skip-reg/) · [Source](day19/skip-reg/)
- [Giữ reset khi sụt áp](https://thinh-2149.github.io/semiconductor-labs/experiments/day-19/bor-release/) · [Source](day19/bor-release/)
- [Trình tự cấp nguồn](https://thinh-2149.github.io/semiconductor-labs/experiments/day-19/rail-order/) · [Source](day19/rail-order/)
- [Tích lũy quá dòng](https://thinh-2149.github.io/semiconductor-labs/experiments/day-19/energy-trip/) · [Source](day19/energy-trip/)
- [Thử cấp lại](https://thinh-2149.github.io/semiconductor-labs/experiments/day-19/hiccup-retry/) · [Source](day19/hiccup-retry/)

## Reproduce

Run python3 build.py to regenerate the approved offline galleries from the committed simulation snapshots. This validates all 22 SHA-256 digests. For browser tests install playwright-core and set CHROME to your Chrome executable, then run node browser.cjs.

For fresh simulation use a separate copy of this directory with Python 3.10+, ngspice, iverilog, vvp and yosys on PATH. Run python3 analog.py and python3 digital.py. Both check the source files and simulate each case. CI archives fresh traces, logs and waveforms. The digital replay must match the RTL results. Analog solver versions may differ in adaptive sampling, so the analog gallery keeps the approved traces while the rerun checks electrical limits and trends.

## Day 18 · Power Path

Every subdirectory contains three numbered SPICE decks with simulator logs, raw outputs and plotted-unit CSV files. The complete traces drive measurements. The gallery uses approximately 300 samples per case with additional markers for extrema and other events. Visual playback speed is illustrative. DC sweep steps are not time steps. The circuits use educational models, idealized sources, lumped components and no process corners or thermal feedback. Diagrams simplify bias and load connections. Use source.cir for exact topology.

- Half-wave and bridge. A 5 V peak sine at 1 kHz drives a 1 kΩ load. The bridge includes two 10 MΩ reference paths. Assertions test the ripple range, peak count and relative ripple over the final 2 ms. Current markers use 0.1 mA as a display threshold.
- Peak memory and Greinacher doubler. Check exponential decay after a single pulse and the output voltage range after repeated charge transfer. The first bar in the doubler shows the positive part of the intermediate node voltage.
- Zener and NPN pass. Check the unloaded region against the resistor divider and verify the regulated region under three bias or load settings. The load uses a smooth current ramp near 0 V.
- PMOS and BJT. Check PMOS integrated charge, final voltage and peak trend. Check BJT emitter sense voltage and low-drive cutoff. The two-transistor circuit limits current and does not implement foldback.
- Buck and inductive release. Check the final two switching periods against an approximate inductor ripple model. Check current just before release, time to reach 10 percent and peak switch voltage. These are simulations, not a hardware construction guide.

## Day 19 · Power Control

Each lab includes rtl.sv, tb.sv, vectors.txt, actual.csv, wave.vcd, sim.log and synth.log. The reference model in digital.py checks three profiles. Each includes one reset and 96 application cycles followed by one reset and 320 seeded stress cycles. Total 1,254 cycles per design. The demo replays the 96 application cycles per profile. CSV includes every cycle. Inputs are synchronous. Hold cfg constant between resets and use the tested settings. These are independent educational blocks with synthetic inputs, not a closed-loop system connected to the Day 18 circuits.

- Ramp and slew. Enable controls a rising reference capped at 180. The bidirectional limiter bounds the step to cfg codes.
- Non-overlap and four-phase. One-bit gate commands reload dead time on every change. The phase mask encodes four offset windows modulo 16. Initial low command can drive the low gate immediately.
- Density and skip. The density generator uses cfg/256. The skip regulator uses hysteresis, a divided clock enable and a synthetic feedback ramp.
- Brownout and sequencing. Reset assertion is synchronous. Three rails follow a shared power-good input and drop immediately at a sampled fault. They are not independent analog rails.
- Energy and retry. Squared current codes integrate with a constant leak, saturation and explicit clear. The retry timer enforces a fixed pause and one test cycle. No real temperature, device protection rating or timing closure is implied.

The generic synthesis command uses synth -noabc and check -assert. There is no physical implementation, sign-off timing, FPGA test or silicon measurement.
