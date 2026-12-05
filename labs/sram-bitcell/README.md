# 6T SRAM Bit Cell

Write one bit into a cross-coupled cell. Precharge the bitlines and watch which side discharges during a read.

[Open interactive demo](https://thinh-2149.github.io/semiconductor-labs/demo/#sram-bitcell) · [Related lab: March C− Memory Test](https://github.com/Thinh-2149/march-memory-test)

## Try the demo

- **Write zero** — Q holds zero after the write wordline falls.
- **Write and read one** — After precharge, BLB falls while BL stays high.
- **Repeated reads** — Three nominal reads preserve zero and repeatedly discharge BL.

Browser model · behavioral cell and illustrative bitline voltages. Read differential is fixed at 0.16 V. The six devices are shown topologically; stability margins require transistor simulation.

## SystemVerilog reference experiment

Digital phase reference for a write-one, hold, precharge and read cycle.

Recorded signals: Phase, WL, Precharge, Stored Q. The [fixed reference results](rtl-samples.csv) are independent of the browser controls.

~~~sh
iverilog -g2012 -s experiment -o reference.vvp reference.sv
vvp reference.vvp
~~~

## SPICE experiment

Level-1 six-transistor cell. Writes one, precharges bitlines, and reads the held bit.

Run `ngspice -b reference.cir` to reproduce the experiment in ngspice 46. The [recorded CSV](spice-samples.csv) contains 150 displayed samples out of 357 solver rows.

Part of the [Semiconductors & Digital IC Design portfolio](https://github.com/Thinh-2149/Thinh-2149).
