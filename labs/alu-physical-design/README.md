# 4-Bit ALU Physical Design

Move from pins to placed cells, clock spine and signal routes. Compare two floorplan sketches and probe the registered ALU function.

[Open interactive demo](https://thinh-2149.github.io/semiconductor-labs/demo/#alu-physical-design) · [Related lab: ADC Capture Peripheral](https://github.com/Thinh-2149/semiconductor-labs/tree/main/labs/adc-capture-peripheral)

## Try the demo

- **Registered function** — The next output edge captures 1000 for 0111 + 0001.
- **Density comparison** — Compare route length at the same lane with the spread floorplan.
- **Route inspection** — Highlight a route and trace its two orthogonal wire directions.

Browser model · schematic cell placement and Manhattan routes in diagram units. Path length is calculated from the drawn route; no OpenROAD, PDK, STA or DRC report is embedded. Functional readout shows the value captured at the next output edge.

## SystemVerilog reference experiment

All 2,048 opcode and operand triples are checked; one representative row per opcode is retained.

Recorded signals: Opcode, A, B, Registered Y. The [fixed reference results](rtl-samples.csv) are independent of the browser controls.

~~~sh
iverilog -g2012 -s experiment -o reference.vvp reference.sv
vvp reference.vvp
~~~

Part of the [Semiconductors & Digital IC Design portfolio](https://github.com/Thinh-2149/Thinh-2149).


## Day 9 · ALU synthesis, clock sweep and architecture comparison

[Report and assumptions](day-09/asic/README.md) · [Metrics](day-09/asic/results.json)

- [ALU synthesis baseline](https://thinh-2149.github.io/semiconductor-labs/alu-physical-design/day-09/alu-synthesis-baseline/)
- [ALU clock constraint sweep](https://thinh-2149.github.io/semiconductor-labs/alu-physical-design/day-09/alu-clock-constraint-sweep/)
- [ALU area / timing trade-off](https://thinh-2149.github.io/semiconductor-labs/alu-physical-design/day-09/alu-area-timing-tradeoff/)
