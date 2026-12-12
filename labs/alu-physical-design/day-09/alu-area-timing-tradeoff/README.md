# ALU area / timing trade-off

So sánh ripple-carry và carry-lookahead dùng cùng 8 opcode, cùng thư viện và cùng quy ước tính timing.

Baseline: [ALU Physical Design](https://github.com/Thinh-2149/semiconductor-labs/tree/main/labs/alu-physical-design).

2064 checked Icarus vectors.

```sh
iverilog -g2012 -s tb -o simulation rtl.sv test.sv
vvp simulation
yosys -p 'read_verilog -sv rtl.sv; synth -top lab -noabc; check -assert; write_json netlist.json'
```

| Port | Signal |
|---|---|
| x | A |
| y | B |
| z | Opcode |
| a | Output đã ghi |
| b | Logic hiện tại |
| c | Opcode đã nhận |
