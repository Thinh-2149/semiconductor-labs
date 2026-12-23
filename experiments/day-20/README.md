# Signal Atlas · Day 20 · 23 December 2026

[Open Signal Atlas](https://thinh-2149.github.io/semiconductor-labs/experiments/day-20/)

- [Bias spring](https://thinh-2149.github.io/semiconductor-labs/experiments/day-20/bias-spring/) · [Source](bias-spring/)
- [Cargo lift](https://thinh-2149.github.io/semiconductor-labs/experiments/day-20/cargo-lift/) · [Source](cargo-lift/)
- [Miller bridge](https://thinh-2149.github.io/semiconductor-labs/experiments/day-20/miller-bridge/) · [Source](miller-bridge/)
- [Bypass tunnel](https://thinh-2149.github.io/semiconductor-labs/experiments/day-20/bypass-tunnel/) · [Source](bypass-tunnel/)
- [Gain exchange](https://thinh-2149.github.io/semiconductor-labs/experiments/day-20/gain-exchange/) · [Source](gain-exchange/)
- [Photon desk](https://thinh-2149.github.io/semiconductor-labs/experiments/day-20/photon-desk/) · [Source](photon-desk/)
- [Resonant ridge](https://thinh-2149.github.io/semiconductor-labs/experiments/day-20/resonant-ridge/) · [Source](resonant-ridge/)
- [Signal eclipse](https://thinh-2149.github.io/semiconductor-labs/experiments/day-20/signal-eclipse/) · [Source](signal-eclipse/)
- [Phase loom](https://thinh-2149.github.io/semiconductor-labs/experiments/day-20/phase-loom/) · [Source](phase-loom/)
- [Peak district](https://thinh-2149.github.io/semiconductor-labs/experiments/day-20/peak-district/) · [Source](peak-district/)

Run python3 build.py to verify 11 approved HTML digests and generate the demo files. Open deliverables/Day-20-Signal-Atlas.html offline. Each project also has a portable index.html with its own starting scene and the paired study built in. Select any parameter to load one of three simulations. Use the slider or arrow keys to inspect individual samples. The .cir button exports the selected ngspice deck.

## Reproduce

Run from this directory with Python 3.10+ and ngspice on PATH (tested with ngspice 47). Set NGSPICE to the absolute executable path if needed. Each run replaces generated evidence. Save a separate copy before rerunning.

1. Run python run.py to verify 30 committed decks and check every complex output against the corresponding small-signal transfer function in circuit(). After a run each case folder contains source.cir, sim.log and raw.txt (Hz, real, imaginary). The delivered run is recorded in checks.log.
2. Run python build.py in the original checkout with the committed snapshot. Solver versions may differ in rounding. CI stores fresh traces separately in the verification artifact.
3. Install playwright-core for Node.js, set CHROME to the Chrome executable and run node browser.cjs. See browser.log for recorded desktop and mobile-width results. Device widths are emulated.

## Interpretation

The AC input has unit amplitude. The reported gain is 20 log10 of the magnitude in V/V. Phase is the principal angle in degrees. Frequency samples span 10 Hz to 100 MHz at 100 intervals per decade. Markers pick the nearest sampled response, so narrow extrema may differ from continuous predictions. Motion is illustrative, slowed and sometimes normalized. The numbers and shapes use stored sweeps. No live simulator or physical measurements are involved.

| Study | Design and test |
|---|---|
| Bias spring | Diode-connected NMOS. Check the pole moves up with the square root of bias current. |
| Cargo lift | NMOS follower with ideal bias. Check increasing capacitive load reduces bandwidth. |
| Miller bridge | Inverting common-source stage with gate resistance. Check complex feedthrough and bandwidth loss. |
| Bypass tunnel | Source degeneration with parallel bypass. The marker is 3 dB above the low-frequency plateau. |
| Gain exchange | One-pole OTA with ideal buffer. Compare the measured low-frequency gain and bandwidth product. |
| Photon desk | Photocurrent proxy and finite-gain ideal voltage amplifier. Increasing feedback capacitance lowers bandwidth. |
| Resonant ridge | Series RLC. Count samples within 3 dB of unity and confirm the same sampled peak frequency. |
| Signal eclipse | Series trap with loss. Check the dip moves down with increasing capacitance. |
| Phase loom | Ideal all-pass stage. Check unity magnitude and the declining quadrature frequency. |
| Peak district | Equal-RC Sallen–Key. Check for a peak above 15 dB at gain 2.6. |

All 701 complex ratios per case must match the analytical prediction within 0.1% relative error. The first four studies use level-1 MOSFETs without body effect or channel-length modulation. Only explicitly specified capacitances are modeled. Ideal sources omit extra poles, slew limits and clipping. The results are educational and do not establish silicon performance.
