# MOSFET Curve Tracer

Bias one NMOS at a time. Follow one gate voltage across the drain sweep or cut through the family at fixed drain bias.

[Open interactive demo](https://thinh-2149.github.io/semiconductor-labs/demo/#mosfet-curve-tracer) · [Related lab: Diode I–V Sweep](https://github.com/Thinh-2149/semiconductor-labs/tree/main/labs/diode-iv-sweep)

## Try the demo

- **Gate slice** — At fixed VDS, move VGS through 0.45 V and watch conduction begin.
- **Drain sweep** — At fixed VGS, move the drain probe through the knee.
- **Zero drain** — VDS = 0 gives zero current even with the gate on.

Browser model · square-law NMOS with channel-length modulation. Illustrative parameters: Vth = 0.45 V, k = 1.1 mA/V², λ = 0.025 V⁻¹. No foundry model is used.

## SystemVerilog reference experiment

Controller enumerates a three-by-four bias grid, drain index first.

Recorded signals: Index, Gate, Drain. The [fixed reference results](rtl-samples.csv) are independent of the browser controls.

~~~sh
iverilog -g2012 -s experiment -o reference.vvp reference.sv
vvp reference.vvp
~~~

## SPICE experiment

Level-1 device, W/L = 10, VGS = 1.2 V, 27 °C.

Run `ngspice -b reference.cir` to reproduce the experiment in ngspice 46. The [recorded CSV](spice-samples.csv) contains 91 displayed samples out of 91 solver rows.

Part of the [Semiconductors & Digital IC Design portfolio](https://github.com/Thinh-2149/Thinh-2149).
