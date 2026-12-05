# Successive Approximation ADC Controller

The digital controller tries bits from 7 to 0. A high comparator decision keeps the trial bit. The testbench uses an ideal DAC and comparator and holds the input constant across eight decisions.

[Open the interactive demo](https://thinh-2149.github.io/semiconductor-labs/sar-adc-controller/) · [GitHub Actions](https://github.com/Thinh-2149/sar-adc-controller/actions/workflows/verify.yml)

## Circuit

```mermaid
flowchart LR
    A["Start conversion"] --> B["Trial code register"] --> C["External comparator"] --> D["Keep or clear bit"] --> E["Result register"]
```

## Signal interface

| Signal | Direction | Width (bits) | Meaning |
| --- | --- | --- | --- |
| `clk` | in | 1 | Rising-edge clock. |
| `reset` | in | 1 | Active-high synchronous reset. |
| `start` | in | 1 | Begin when idle. |
| `comparator_high` | in | 1 | Held analog input is at least the level represented by trial. |
| `trial` | out | 8 | Current candidate DAC code. |
| `result` | out | 8 | Completed conversion. |
| `busy`, `done` | out | 1 | Conversion active and one-cycle completion pulse. |

Clock and reset are synchronous to the rising edge. Apply reset for at least one rising edge before driving a transaction.

## Experiments and checks

- **Lower rail.** Convert level zero. All trial bits cleared. Output 0.
- **Across midscale.** Convert 127, then convert 128. Adjacent inputs produced 01111111 and 10000000.
- **Upper rail.** Convert the maximum input level. All eight trial bits kept. Output 255.

The interactive controls run a JavaScript model. Open **Recorded RTL samples** to inspect captured simulator output for the deployed commit. Input code 173 with an ideal comparator. All 256 quantized input levels were also checked.

## Reproduce

Install Icarus Verilog, Yosys, Node.js and Bash. From the repository root run

```sh
bash verify.sh
python3 -m http.server 8000 --directory dist
```

Open `http://localhost:8000/` to explore the locally built page. The self-checking SystemVerilog testbench stops on an incorrect result. Yosys synthesizes the top module and runs `check -assert` on its netlist. The `rtl-verification` artifact includes the VCD waveform, CSV and JSON samples, simulation and synthesis logs, and the synthesized JSON netlist. The final Actions job opens the deployed revision at 390 px, runs all three browser scenarios and validates the source link and recorded samples.
