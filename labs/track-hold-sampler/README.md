# Track-and-Hold Sampler

Choose when the switch opens. See how much of a DC input reaches the capacitor and how far the held voltage drifts.

[Open interactive demo](https://thinh-2149.github.io/semiconductor-labs/demo/#track-hold-sampler) · [Related lab: Hysteresis Comparator](https://github.com/Thinh-2149/semiconductor-labs/tree/main/labs/hysteresis-comparator)

## Try the demo

- **Settle first** — After eight acquisition time constants the sampled voltage is close to the input.
- **Short aperture** — Closing the track phase early produces a large acquisition error.
- **Long hold** — Extend the hold and measure the increase in droop.

Browser model · first-order RC acquisition, followed by exponential leakage to ground. Acquisition τ = 1 µs; hold τ = 40 µs. Capacitor starts discharged.

## SystemVerilog reference experiment

A four-cycle track aperture and one-cycle sample-valid strobe.

Recorded signals: Phase, Track, Valid. The [fixed reference results](rtl-samples.csv) are independent of the browser controls.

~~~sh
iverilog -g2012 -s experiment -o reference.vvp reference.sv
vvp reference.vvp
~~~

## SPICE experiment

1 nF, 1 kΩ on resistance and 40 kΩ leakage. Leakage is active during acquisition too.

Run `ngspice -b reference.cir` to reproduce the experiment in ngspice 46. The [recorded CSV](spice-samples.csv) contains 150 displayed samples out of 229 solver rows.

Part of the [Semiconductors & Digital IC Design portfolio](https://github.com/Thinh-2149/Thinh-2149).
