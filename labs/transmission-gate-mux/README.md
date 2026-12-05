# Transmission Gate Multiplexer

Route one of two voltages through a pass switch. Compare the high level from an NMOS alone with a complementary transmission gate.

[Open interactive demo](https://thinh-2149.github.io/semiconductor-labs/demo/#transmission-gate-mux) · [Related lab: CMOS Inverter Characterization](https://github.com/Thinh-2149/semiconductor-labs/tree/main/labs/cmos-inverter)

## Try the demo

- **Select A** — Select A and verify the output follows A.
- **Select B** — Select the low B input to obtain a low output.
- **Pass a high** — Compare the high-level ceiling with the CMOS pair at the same sampling time.

Browser model · first-order pass switch, fixed 0.45 V NMOS threshold and 0.12 ns RC time constant. Output is sampled after a transition from 0 V.

## SystemVerilog reference experiment

All eight combinations of the two data bits and select are checked.

Recorded signals: A, B, Select, Output. The [fixed reference results](rtl-samples.csv) are independent of the browser controls.

~~~sh
iverilog -g2012 -s experiment -o reference.vvp reference.sv
vvp reference.vvp
~~~

## SPICE experiment

Selected high input drives 25 fF. NMOS and complementary switch share a stimulus.

Run `ngspice -b reference.cir` to reproduce the experiment in ngspice 46. The [recorded CSV](spice-samples.csv) contains 114 displayed samples out of 114 solver rows.

Part of the [Semiconductors & Digital IC Design portfolio](https://github.com/Thinh-2149/Thinh-2149).
