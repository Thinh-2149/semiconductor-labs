# Day 16 · [Sensor Atlas](https://thinh-2149.github.io/semiconductor-labs/experiments/day-16/)

- [Mắt quang](https://thinh-2149.github.io/semiconductor-labs/experiments/day-16/photo-tia/) · [Source](photo-tia/)
- [Đón nắng](https://thinh-2149.github.io/semiconductor-labs/experiments/day-16/solar-mpp/) · [Source](solar-mpp/)
- [Nhiệt kế silicon](https://thinh-2149.github.io/semiconductor-labs/experiments/day-16/bjt-ctat/) · [Source](bjt-ctat/)
- [Hai transistor](https://thinh-2149.github.io/semiconductor-labs/experiments/day-16/delta-vbe-ptat/) · [Source](delta-vbe-ptat/)
- [Cầu biến dạng](https://thinh-2149.github.io/semiconductor-labs/experiments/day-16/strain-quarter/) · [Source](strain-quarter/)
- [La bàn Hall](https://thinh-2149.github.io/semiconductor-labs/experiments/day-16/hall-polarity/) · [Source](hall-polarity/)
- [Nhịp gõ](https://thinh-2149.github.io/semiconductor-labs/experiments/day-16/piezo-relax/) · [Source](piezo-relax/)
- [Dấu chạm](https://thinh-2149.github.io/semiconductor-labs/experiments/day-16/touch-rc/) · [Source](touch-rc/)
- [Hạt nhiệt NTC](https://thinh-2149.github.io/semiconductor-labs/experiments/day-16/ntc-beta/) · [Source](ntc-beta/)
- [Dây đo Pt100](https://thinh-2149.github.io/semiconductor-labs/experiments/day-16/rtd-leads/) · [Source](rtd-leads/)

## Reproduce

Use Python 3.10+ and ngspice on PATH. Run python3 verify.py in this directory to verify 30 decks and generate logs, traces and CSV files under labs/. CI archives the results. To run browser checks, install playwright-core, set CHROME to the Chrome executable and run node browser.cjs after simulation. The interactive figures replay approved data from demo-data.js. The large number refers to the marked measurement and the cursor shows the selected sample.

## Interpretation and limits

- Photocurrent and solar cell. A current input and ideal controlled source model the TIA. The one-diode cell has no series resistance. Only power delivered to the load is plotted. The maximum is sampled at 1 mV intervals.
- BJT temperature. Equal NPN models use 200 forward gain and 1 fA saturation current. Temperature is swept by ngspice. The CTAT check bounds slope and room temperature voltage, while the PTAT check uses thermal voltage times the logarithm of the branch current ratio.
- Strain and Hall. Bridge resistor modulation and an ideal Hall voltage source use a control voltage numerically equal to microstrain or millitesla. The needle displays field polarity and relative magnitude, not geographic direction. Loading is included.
- Piezo and touch. A current pulse and first-order RC networks omit mechanical resonance, parasitics and controller noise. Touch timing is the first sampled point at or above half supply. Piezo peak and decay are checked against a first-order RC solution.
- NTC and Pt100. Control voltage numerically encodes degrees Celsius. The NTC uses a single beta. Pt100 uses a linear approximation, with 1 microohm for nominal zero lead resistance. Readout assumes zero lead resistance, exposing two-wire error. No self-heating or process corners.

All results are educational simulations, not bench measurements. 
