# Semiconductor Labs

Reproducible experiments in device physics, CMOS, mixed-signal circuits and ASIC implementation.

[Browse the lab portal](https://thinh-2149.github.io/semiconductor-labs/) · [Verification runs](../../actions/workflows/verify.yml)

[Six engineering experiments](experiments/) · [Interactive results](https://thinh-2149.github.io/semiconductor-labs/experiments/)

| Lab | Source | Interactive demo |
| --- | --- | --- |
| Diode I–V Sweep | [Source](labs/diode-iv-sweep) | [Open demo](https://thinh-2149.github.io/semiconductor-labs/demo/#diode-iv-sweep) |
| MOSFET Curve Tracer | [Source](labs/mosfet-curve-tracer) | [Open demo](https://thinh-2149.github.io/semiconductor-labs/demo/#mosfet-curve-tracer) |
| CMOS Inverter Characterization | [Source](labs/cmos-inverter) | [Open demo](https://thinh-2149.github.io/semiconductor-labs/demo/#cmos-inverter) |
| Transmission Gate Multiplexer | [Source](labs/transmission-gate-mux) | [Open demo](https://thinh-2149.github.io/semiconductor-labs/demo/#transmission-gate-mux) |
| Ring Oscillator Counter | [Source](labs/ring-oscillator-counter) | [Open demo](https://thinh-2149.github.io/semiconductor-labs/demo/#ring-oscillator-counter) |
| 6T SRAM Bit Cell | [Source](labs/sram-bitcell) | [Open demo](https://thinh-2149.github.io/semiconductor-labs/demo/#sram-bitcell) |
| Hysteresis Comparator | [Source](labs/hysteresis-comparator) | [Open demo](https://thinh-2149.github.io/semiconductor-labs/demo/#hysteresis-comparator) |
| R–2R Ladder DAC | [Source](labs/r2r-ladder-dac) | [Open demo](https://thinh-2149.github.io/semiconductor-labs/demo/#r2r-ladder-dac) |
| Track-and-Hold Sampler | [Source](labs/track-hold-sampler) | [Open demo](https://thinh-2149.github.io/semiconductor-labs/demo/#track-hold-sampler) |
| Flash ADC Encoder | [Source](labs/flash-adc-encoder) | [Open demo](https://thinh-2149.github.io/semiconductor-labs/demo/#flash-adc-encoder) |
| SAR ADC Linearity | [Source](labs/sar-adc-linearity) | [Open demo](https://thinh-2149.github.io/semiconductor-labs/demo/#sar-adc-linearity) |
| Successive Approximation ADC Controller | [Source](labs/sar-adc-controller) | [Open demo](https://thinh-2149.github.io/semiconductor-labs/sar-adc-controller/) |
| ADC Capture Peripheral | [Source](labs/adc-capture-peripheral) | [Open demo](https://thinh-2149.github.io/semiconductor-labs/demo/#adc-capture-peripheral) |
| 4-Bit ALU Physical Design | [Source](labs/alu-physical-design) | [Open demo](https://thinh-2149.github.io/semiconductor-labs/demo/#alu-physical-design) |

Each lab's SOURCE.md records the original commit. The files under upstream-workflows preserve the original build instructions for reference. The root workflow runs verification and assembles the site. Original reference datasets retain their provenance and operating conditions.

Run a reference experiment from its lab directory with Icarus Verilog and ngspice where applicable. For a full run on Linux, use `bash scripts/verify-and-build.sh` with Icarus Verilog, Yosys, Node.js and ngspice installed.

## Day 11 · Devices and CMOS

[Browse ten verified ngspice studies](https://thinh-2149.github.io/semiconductor-labs/experiments/day-11/)

## Day 12 · Mixed-signal

[Explore ten verified SPICE and SAR studies](https://thinh-2149.github.io/semiconductor-labs/experiments/day-12/)

## Day 13 · ASIC / RTL

[Explore six ALU variants and four equivalence studies](https://thinh-2149.github.io/semiconductor-labs/experiments/day-13/)

## Day 15 · Analog Motion V2

[Explore ten interactive analog studies](https://thinh-2149.github.io/semiconductor-labs/experiments/day-15/) · [Source, tests and measurements](experiments/day-15/)

## Day 16 · Sensor Atlas

[Explore ten sensor circuits](https://thinh-2149.github.io/semiconductor-labs/experiments/day-16/) · [Source and verification](experiments/day-16/)

## Day 17 · Signal Studio

[Replay ten sensor RTL designs](https://thinh-2149.github.io/semiconductor-labs/experiments/day-17/) · [SystemVerilog, tests and synthesis](experiments/day-17/)

## Days 18 and 19 · Power management

[Power Path · ten analog experiments](https://thinh-2149.github.io/semiconductor-labs/experiments/day-18/) · [Power Control · ten RTL designs](https://thinh-2149.github.io/semiconductor-labs/experiments/day-19/) · [Sources and verification](experiments/power18-19/)

## Day 20 · Signal Atlas

[Explore ten AC studies](https://thinh-2149.github.io/semiconductor-labs/experiments/day-20/) · [Circuits, equations and verification](experiments/day-20/)

## Day 21 · Pixel Works

[Explore ten image processing kernels](https://thinh-2149.github.io/semiconductor-labs/experiments/day-21/) · [RTL, testbenches and verification](experiments/day-21/)

## Day 22 · Logic in Motion

[Explore ten transistor-level CMOS cells](https://thinh-2149.github.io/semiconductor-labs/experiments/day-22/) · [Netlists, timing and verification](experiments/day-22/)

## Day 23 · Wafer Sort

[Explore ten wafer test demos](https://thinh-2149.github.io/semiconductor-labs/experiments/day-23/) · [RTL, testbenches and verification](experiments/day-23/)
