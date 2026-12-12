# ALU clock constraint sweep

Kéo chu kỳ clock và theo dõi slack setup ước tính của một netlist cố định. Khoảng cách tới vạch 0 thể hiện dư hay thiếu ngân sách.

Baseline: [ALU Physical Design](https://github.com/Thinh-2149/semiconductor-labs/tree/main/labs/alu-physical-design).

16 checked Icarus vectors.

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
