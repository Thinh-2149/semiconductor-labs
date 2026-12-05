#!/usr/bin/env bash
set -euo pipefail
mkdir -p build
iverilog -g2012 -Wall -s testbench -o build/test.vvp rtl/sar_adc_controller.sv tb/testbench.sv
vvp build/test.vvp | tee build/simulation.log
yosys -p 'read_verilog -sv rtl/sar_adc_controller.sv; synth -top sar_adc_controller; check -assert; stat; write_json build/netlist.json' | tee build/synthesis.log
node scripts/build-site.cjs
