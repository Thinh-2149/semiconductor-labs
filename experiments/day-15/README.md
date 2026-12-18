# Day 15 · Analog Motion V2

[Gallery](https://thinh-2149.github.io/semiconductor-labs/experiments/day-15/)

- [Tỉ lệ gương dòng](https://thinh-2149.github.io/semiconductor-labs/experiments/day-15/mirror-ratio/)
- [Ngưỡng làm việc của gương dòng](https://thinh-2149.github.io/semiconductor-labs/experiments/day-15/mirror-compliance/)
- [Chia dòng vi sai](https://thinh-2149.github.io/semiconductor-labs/experiments/day-15/pair-steering/)
- [Dải điện áp đồng pha](https://thinh-2149.github.io/semiconductor-labs/experiments/day-15/pair-common-mode/)
- [Bám nguồn dưới tải](https://thinh-2149.github.io/semiconductor-labs/experiments/day-15/source-follower-load/)
- [Khuếch đại nguồn chung](https://thinh-2149.github.io/semiconductor-labs/experiments/day-15/common-source-gain/)
- [Trễ đường dây RC](https://thinh-2149.github.io/semiconductor-labs/experiments/day-15/rc-wire-flight/)
- [Xuyên nhiễu điện dung](https://thinh-2149.github.io/semiconductor-labs/experiments/day-15/capacitive-crosstalk/)
- [Tụ cục bộ và sụt áp](https://thinh-2149.github.io/semiconductor-labs/experiments/day-15/decap-pulse/)
- [Xung trên đường mass](https://thinh-2149.github.io/semiconductor-labs/experiments/day-15/ground-bounce/)

Run `python3 verify.py` with ngspice on PATH to check the 30 source decks and reproduce CSV, raw traces and logs under studies/. The gallery replays the approved samples in demo-data.js. Moving dots illustrate signal flow. For browser tests install playwright-core, set CHROME to the browser executable and run `node browser.cjs` after simulation.

Each case contains the deck, simulator log, raw trace and plotted CSV. See measure() in verify.py for numerical tolerances. Idealized Level 1 NMOS, no body effect or channel length modulation, lumped parasitics. Thresholds are sampled on the DC grid. No process qualification, extracted layout or silicon measurements.
## Measurements
- Tỉ lệ gương dòng — Iout tại 1,2 V (µA) — 0.5 × → 20.0, 1 × → 40.0, 2 × → 80.0
- Ngưỡng làm việc của gương dòng — Vout đầu tiên đạt 99% Iref (V) — 20 µA → 0.205, 50 µA → 0.32, 100 µA → 0.455
- Chia dòng vi sai — Độ dốc I trái ở 0 mV (µS) — 40 µA → 89.44182, 80 µA → 126.49048, 160 µA → 178.885
- Dải điện áp đồng pha — Vcm đầu tiên đạt 95% dòng cuối (V) — 0.6 V → 0.65, 0.7 V → 0.795, 0.8 V → 0.94
- Bám nguồn dưới tải — Vout tại Vin = 1,5 V (V) — 5 kΩ → 0.5, 15 kΩ → 0.66667, 45 kΩ → 0.79044
- Khuếch đại nguồn chung — Độ lợi tại Vin = 0,8 V (V/V) — 3 kΩ → -0.72, 6 kΩ → -1.44, 9 kΩ → -2.16
- Trễ đường dây RC — Trễ qua mức 50% (ps) — 200 Ω → 28.16485, 600 Ω → 83.30935, 1200 Ω → 166.42194
- Xuyên nhiễu điện dung — Đỉnh xung dương (mV) — 10 fF → 156.4227, 35 fF → 449.80883, 80 fF → 778.19253
- Tụ cục bộ và sụt áp — Sụt áp cực đại (mV) — 0.2 nF → 79.52319, 1 nF → 51.54701, 5 nF → 15.0919
- Xung trên đường mass — Đỉnh khi dòng tăng (mV) — 0.5 nH → 20.0, 1 nH → 40.0, 2 nH → 80.0
