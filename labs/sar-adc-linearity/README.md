# SAR ADC Linearity

Inspect the transitions of an 8-bit SAR converter. Distinguish a uniform offset from a change in the MSB weight.

[Open interactive demo](https://thinh-2149.github.io/semiconductor-labs/demo/#sar-adc-linearity) · [Related lab: Flash ADC Encoder](https://github.com/Thinh-2149/semiconductor-labs/tree/main/labs/flash-adc-encoder)

## Try the demo

- **Ideal converter** — Interior bins have one nominal LSB of width; endpoint DNL/INL are near zero.
- **Uniform offset** — All thresholds shift together while endpoint-corrected linearity stays near zero.
- **MSB mismatch** — Inspect the enlarged bin immediately below the 127→128 transition.

Browser model · deterministic SAR decisions; thresholds found by binary search to ≈0.00032 nominal LSB. Endpoint fit uses transitions 1 and 255. Rail bins 0 and 255 are excluded from width statistics.

## SystemVerilog reference experiment

The captured comparator level is 173. Eight decisions generate the final output.

Recorded signals: Bit, Trial, Keep. The [fixed reference results](rtl-samples.csv) are independent of the browser controls.

~~~sh
iverilog -g2012 -s experiment -o reference.vvp reference.sv
vvp reference.vvp
~~~

Part of the [Semiconductors & Digital IC Design portfolio](https://github.com/Thinh-2149/Thinh-2149).
