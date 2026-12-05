# ADC Capture Peripheral

Track an eight-decision conversion into a two-entry FIFO. Slow the APB reader until the peripheral drops a sample and raises its sticky interrupt.

[Open interactive demo](https://thinh-2149.github.io/semiconductor-labs/demo/#adc-capture-peripheral) · [Related lab: 4-Bit ALU Physical Design](https://github.com/Thinh-2149/semiconductor-labs/tree/main/labs/alu-physical-design)

## Try the demo

- **Capture in order** — The APB reader receives 30, AD, 80, F5 in hexadecimal order.
- **FIFO overrun** — Only two samples fit. New arrivals are dropped and IRQ remains asserted.
- **Clear and recover** — Drain, clear IRQ, then capture and read the new sample 5A.

Browser model · ideal comparator, 8-bit SAR, two-entry FIFO, drop-newest overrun and write-one-to-clear interrupt. Each row is one transaction event. This review does not include an extracted digital layout.

## SystemVerilog reference experiment

Two-entry FIFO, drop-newest policy, sticky overrun and W1C recovery. The ADC decisions and bus timing are modeled separately in the interactive panel.

Recorded signals: Cycle, FIFO words, IRQ, Last read. The [fixed reference results](rtl-samples.csv) are independent of the browser controls.

~~~sh
iverilog -g2012 -s experiment -o reference.vvp reference.sv
vvp reference.vvp
~~~

Part of the [Semiconductors & Digital IC Design portfolio](https://github.com/Thinh-2149/Thinh-2149).
