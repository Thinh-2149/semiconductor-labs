# CMOS Inverter Characterization

Connect an NMOS and a PMOS to make an inverter. Inspect the switching point, then change the output load.

[Open interactive demo](https://thinh-2149.github.io/semiconductor-labs/demo/#cmos-inverter) · [Related lab: Transmission Gate Multiplexer](https://github.com/Thinh-2149/semiconductor-labs/tree/main/labs/transmission-gate-mux)

## Try the demo

- **Logic rails** — At zero input the output is high. Raise the input to 1.8 V to invert it.
- **Switching point** — In a symmetric inverter the transfer curve crosses Vin = Vout near 0.9 V.
- **Heavy load** — Larger load stretches the transient while the DC transfer curve stays fixed.

Browser model · symmetric square-law DC solver; step response uses an independent 4 kΩ effective resistance. Delay numbers are analytical RC estimates.

## SystemVerilog reference experiment

Functional complement at the two valid input rails; the SPICE reference supplies intermediate voltages.

Recorded signals: Vector, A, Y. The [fixed reference results](rtl-samples.csv) are independent of the browser controls.

~~~sh
iverilog -g2012 -s experiment -o reference.vvp reference.sv
vvp reference.vvp
~~~

## SPICE experiment

Complementary Level-1 pair, 1.8 V supply at 27 °C.

Run `ngspice -b reference.cir` to reproduce the experiment in ngspice 46. The [recorded CSV](spice-samples.csv) contains 150 displayed samples out of 181 solver rows.

Part of the [Semiconductors & Digital IC Design portfolio](https://github.com/Thinh-2149/Thinh-2149).
