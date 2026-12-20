# Signal Studio · 20 December 2026

After building, open deliverables/Day-17-Signal-Studio.html offline. Select a channel to isolate two related designs. Each labs/<slug>/demo.html links to its partner. The emphasized values are sampled after a rising edge. Play, single-step, scrub, or jump to a marked event. Moving dots and other stylized shapes illustrate data and are not physical device measurements.

[Explore Signal Studio](https://thinh-2149.github.io/semiconductor-labs/experiments/day-17/)

- [Khử dòng tối](https://thinh-2149.github.io/semiconductor-labs/experiments/day-17/dark-clamp/) · [RTL and testbench](labs/dark-clamp/)
- [Truy tìm đỉnh công suất](https://thinh-2149.github.io/semiconductor-labs/experiments/day-17/solar-argmax/) · [RTL and testbench](labs/solar-argmax/)
- [Báo nóng ba nhịp](https://thinh-2149.github.io/semiconductor-labs/experiments/day-17/thermal-trip/) · [RTL and testbench](labs/thermal-trip/)
- [Hiệu chuẩn hai điểm](https://thinh-2149.github.io/semiconductor-labs/experiments/day-17/ptat-scale/) · [RTL and testbench](labs/ptat-scale/)
- [Đặt lại điểm không](https://thinh-2149.github.io/semiconductor-labs/experiments/day-17/strain-tare/) · [RTL and testbench](labs/strain-tare/)
- [Đếm lần đảo cực](https://thinh-2149.github.io/semiconductor-labs/experiments/day-17/hall-reversals/) · [RTL and testbench](labs/hall-reversals/)
- [Giữ đỉnh có suy giảm](https://thinh-2149.github.io/semiconductor-labs/experiments/day-17/impact-envelope/) · [RTL and testbench](labs/impact-envelope/)
- [Đo thời gian chạm](https://thinh-2149.github.io/semiconductor-labs/experiments/day-17/touch-latency/) · [RTL and testbench](labs/touch-latency/)
- [Lọc nhiễu xung](https://thinh-2149.github.io/semiconductor-labs/experiments/day-17/ntc-median/) · [RTL and testbench](labs/ntc-median/)
- [Bù dây Pt100](https://thinh-2149.github.io/semiconductor-labs/experiments/day-17/lead-trim/) · [RTL and testbench](labs/lead-trim/)

## Source and scope

The input file ../day-16/demo-data.js is a byte-for-byte copy of [Day 16](https://github.com/Thinh-2149/semiconductor-labs/blob/c76f57f8f2a3c3c8cfc6ce74d0d6e093b3cc2f14/experiments/day-16/demo-data.js), Git blob 67493da7c7debd73464bcd38904282d55aebded5. It is read as JSON data, never executed by the verification code. run.py converts each sensor trace to three 96-sample sequences of unsigned 12-bit values using ideal rounding, saturation, channel-specific scale factors and selected synthetic events. No physical ADC, FPGA timing closure or fabricated device is claimed.

## Reproduction

Use Python 3.10+ with assertions enabled, Icarus Verilog and Yosys on PATH. Run python run.py then python build.py in experiments/day-17 from a full checkout. The original Windows run used Icarus and the YoWASP build of Yosys. For UI checks install playwright-core, set CHROME to the Chrome binary, and run node browser.cjs. The build checks all eleven generated pages against the approved SHA-256 digests. CI archives CSV, VCD, vectors and simulator and synthesis logs.

Each module and its self-checking testbench are under labs. See design.py for independent reference logic. For every module, three reset cycles plus 288 application samples and 512 additional edge, reset and seeded random cycles give 803 checked cycles. The SystemVerilog bench checks all three outputs after every rising edge. actual.csv and waves.vcd come from simulation. The gallery uses only the application samples. Yosys synth -noabc and check -assert check generic synthesis and structural integrity. No process library, frequency, area or power target was evaluated.

## Design limits

- The dark clamp uses known synthetic offsets. The solar peak index is zero-based, with strictly greater updates and a zero initial maximum.
- Thermal trip only qualifies hot samples. It clears immediately on recovery. PTAT requires b greater than a and applies integer truncation after scaling. Its combinational divider has no latency optimization.
- Tare is marked on cycles 0, 32, 72. The Hall counter counts polarity reversals outside the dead band, not the initial pole. Use bounded acquisitions before the signed 16-bit count overflows.
- Peak decay uses 35 codes per 0.05 ms sample. The touch timer counts samples at 0.1 µs, saturates at 32767 and holds until reset. The bench clock is accelerated.
- The median test injects isolated spikes at 20, 51, 79. Pt100 assumes known lead resistance, 1 mA excitation, 40 µV/code, and a linear model over 0–100 °C. Truncation can leave a one-degree difference.
