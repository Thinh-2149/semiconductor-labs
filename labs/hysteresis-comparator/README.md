# Hysteresis Comparator

Send the same voltage through two thresholds in opposite directions. Observe the output memory between the thresholds.

[Open interactive demo](https://thinh-2149.github.io/semiconductor-labs/demo/#hysteresis-comparator) · [Related lab: Track-and-Hold Sampler](https://github.com/Thinh-2149/semiconductor-labs/tree/main/labs/track-hold-sampler)

## Try the demo

- **Rising crossing** — A rising input must reach the upper threshold before the output sets.
- **Falling crossing** — A falling input clears the output at the lower threshold.
- **In-band ripple** — Noise inside the band preserves the selected initial state.

Browser model · ideal Schmitt thresholds centered at 0.9 V. The deterministic ripple has no random seed or semiconductor noise model.

## SystemVerilog reference experiment

Two digital thresholds retain history for a sample inside the band.

Recorded signals: Cycle, Sample, Output. The [fixed reference results](rtl-samples.csv) are independent of the browser controls.

~~~sh
iverilog -g2012 -s experiment -o reference.vvp reference.sv
vvp reference.vvp
~~~

## SPICE experiment

Behavioral saturating amplifier with positive resistor feedback.

Run `ngspice -b reference.cir` to reproduce the experiment in ngspice 46. The [recorded CSV](spice-samples.csv) contains 150 displayed samples out of 348 solver rows.

Part of the [Semiconductors & Digital IC Design portfolio](https://github.com/Thinh-2149/Thinh-2149).
