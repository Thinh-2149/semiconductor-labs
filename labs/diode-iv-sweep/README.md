# Diode I–V Sweep

Move the probe through reverse and forward bias. At what voltage does the current start to rise sharply?

[Open interactive demo](https://thinh-2149.github.io/semiconductor-labs/demo/#diode-iv-sweep) · [Related lab: MOSFET Curve Tracer](https://github.com/Thinh-2149/semiconductor-labs/tree/main/labs/mosfet-curve-tracer)

## Try the demo

- **Reverse bias** — Reverse current approaches −1 nA.
- **Zero crossing** — At exactly zero bias, current is zero.
- **Forward rise** — Compare with 550 mV; the higher bias gives a larger forward current.

Browser model · Shockley diode, Is = 1 nA, n = 1.7, VT = 25.85 mV. Reverse breakdown and series resistance are outside this model.

## SystemVerilog reference experiment

The digital sweep index advances exactly once per enabled clock.

Recorded signals: Cycle, Index. The [fixed reference results](rtl-samples.csv) are independent of the browser controls.

~~~sh
iverilog -g2012 -s experiment -o reference.vvp reference.sv
vvp reference.vvp
~~~

## SPICE experiment

SPICE diode at 27 °C, Is = 1 nA, N = 1.7.

Run `ngspice -b reference.cir` to reproduce the experiment in ngspice 46. The [recorded CSV](spice-samples.csv) contains 141 displayed samples out of 141 solver rows.

Part of the [Semiconductors & Digital IC Design portfolio](https://github.com/Thinh-2149/Thinh-2149).
