# R–2R Ladder DAC

Switch four weighted branches between ground and reference. Change one resistor and inspect the jump across midscale.

[Open interactive demo](https://thinh-2149.github.io/semiconductor-labs/demo/#r2r-ladder-dac) · [Related lab: Ring Oscillator Counter](https://github.com/Thinh-2149/semiconductor-labs/tree/main/labs/ring-oscillator-counter)

## Try the demo

- **All switches low** — All-zero code produces 0 V.
- **Midscale carry** — Step from 0111 to 1000 and read the 100 mV nominal step.
- **Resistor mismatch** — Perturbing the MSB resistor changes the 7→8 step across the full sweep.

Browser model · nodal solution of a four-node unloaded R–2R network. Reference = 1.6 V; mismatch applies to the MSB branch resistor.

## SystemVerilog reference experiment

Four-bit drive pattern and the MSB branch control across the carry boundary.

Recorded signals: Index, Word, MSB. The [fixed reference results](rtl-samples.csv) are independent of the browser controls.

~~~sh
iverilog -g2012 -s experiment -o reference.vvp reference.sv
vvp reference.vvp
~~~

## SPICE experiment

Buffered ideal bit sources, 10 kΩ/20 kΩ ladder, unloaded output.

Run `ngspice -b reference.cir` to reproduce the experiment in ngspice 46. The [recorded CSV](spice-samples.csv) contains 16 displayed samples out of 16 solver rows.

Part of the [Semiconductors & Digital IC Design portfolio](https://github.com/Thinh-2149/Thinh-2149).
