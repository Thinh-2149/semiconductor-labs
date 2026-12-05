# Flash ADC Encoder

Read all seven thresholds in parallel. Flip a comparator bit to investigate how the encoder handles a thermometer-code bubble.

[Open interactive demo](https://thinh-2149.github.io/semiconductor-labs/demo/#flash-adc-encoder) · [Related lab: SAR ADC Linearity](https://github.com/Thinh-2149/semiconductor-labs/tree/main/labs/sar-adc-linearity)

## Try the demo

- **Below first threshold** — All comparators are low and the code is zero.
- **Eight bins** — Sweep 0–1600 mV to visit each of the eight valid codes.
- **Thermometer bubble** — Flip a bit between asserted neighbors to raise the invalid flag.

Browser model · ideal 3-bit flash thresholds on 0–1.6 V. Bit 0 is the lowest threshold. Invalid thermometer words are flagged; the displayed count is diagnostic only.

## SystemVerilog reference experiment

Every possible seven-bit comparator word is checked, including words with bubbles.

Recorded signals: Word, Ones, Valid. The [fixed reference results](rtl-samples.csv) are independent of the browser controls.

~~~sh
iverilog -g2012 -s experiment -o reference.vvp reference.sv
vvp reference.vvp
~~~

## SPICE experiment

Seven ideal behavioral comparators spaced by 0.2 V.

Run `ngspice -b reference.cir` to reproduce the experiment in ngspice 46. The [recorded CSV](spice-samples.csv) contains 80 displayed samples out of 80 solver rows.

Part of the [Semiconductors & Digital IC Design portfolio](https://github.com/Thinh-2149/Thinh-2149).
