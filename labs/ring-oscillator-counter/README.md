# Ring Oscillator Counter

Count rising edges from an odd-stage inverter ring inside a measurement window. Compare the counter estimate with the underlying period.

[Open interactive demo](https://thinh-2149.github.io/semiconductor-labs/demo/#ring-oscillator-counter) · [Related lab: R–2R Ladder DAC](https://github.com/Thinh-2149/semiconductor-labs/tree/main/labs/r2r-ladder-dac)

## Try the demo

- **Three versus five** — Change three stages to five and compare the period.
- **Load the ring** — At fixed stage count, increasing load reduces the rising-edge count.
- **Right boundary** — Rises at 0 and 1.5 ns count; the rise exactly at 3 ns is excluded.

Browser model · ideal delayed inverter ring with a fixed startup phase. Period = 2 × stages × stage delay; each stage delay scales with load. The counting interval includes its start and excludes its end.

## SystemVerilog reference experiment

Count rising samples only when the measurement gate is open.

Recorded signals: Tick, Gate, Level, Count. The [fixed reference results](rtl-samples.csv) are independent of the browser controls.

~~~sh
iverilog -g2012 -s experiment -o reference.vvp reference.sv
vvp reference.vvp
~~~

## SPICE experiment

Odd three-inverter loop, explicit initial condition and 100 fF loads.

Run `ngspice -b reference.cir` to reproduce the experiment in ngspice 46. The [recorded CSV](spice-samples.csv) contains 150 displayed samples out of 411 solver rows.

Part of the [Semiconductors & Digital IC Design portfolio](https://github.com/Thinh-2149/Thinh-2149).
