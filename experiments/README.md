# Engineering experiments

[Open all six experiments](https://thinh-2149.github.io/semiconductor-labs/experiments/)

| Experiment | Method and checks |
| --- | --- |
| Diode I–V vs temperature | Shockley model, three temperature sweeps and signs at forward, reverse and zero bias. |
| NMOS output characteristics | Level-1 square-law model, three gate bias levels and cutoff behavior. |
| CMOS inverter sizing | Level-1 DC calculation, three PMOS/NMOS ratios and switching-point ordering. |
| CMOS inverter load and delay | First-order RC plots plus transistor-level ngspice measurements at 10, 30 and 90 fF. |
| R–2R DAC branch mismatch | Nodal solve, baseline comparison and midscale behavior for three resistor values. |
| SAR ADC offset and MSB weight | Behavioral 8-bit model with input sweeps and boundary checks. |

Run `node experiments/sweeps.mjs build/experiments` to reproduce the model tables and checks from the repository root. Run `ngspice -b experiments/cmos-transient.cir` to regenerate the transistor-level transient measurements. The root CI uploads verified CSVs, ngspice logs and waveforms. The approved exhibit uses six independent layouts. CI checks that the numbers embedded in each interface match the regenerated datasets. The delay scope labels the RC model, and links separately to the transistor-level measurements.
