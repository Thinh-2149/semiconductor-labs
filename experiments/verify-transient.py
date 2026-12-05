"""Check measured inverter delays from the ngspice batch log."""
import csv
import re
import sys
from pathlib import Path

log = Path(sys.argv[1]).read_text(encoding="utf-8")
values = {}
for name, value in re.findall(
    r"^\s*(tp(?:hl|lh)(?:10|30|90))\s*=\s*([-+\d.eE]+)", log, re.MULTILINE
):
    values[name] = float(value)

for edge in ("tplh", "tphl"):
    samples = [values[f"{edge}{load}"] for load in (10, 30, 90)]
    if not 0 < samples[0] < samples[1] < samples[2]:
        raise ValueError(f"{edge}: delays should rise with load, got {samples}")

with Path(sys.argv[2]).open("w", encoding="utf-8", newline="") as output:
    writer = csv.writer(output)
    writer.writerow(("load_fF", "tPLH_ps", "tPHL_ps"))
    for load in (10, 30, 90):
        writer.writerow((load, values[f"tplh{load}"] * 1e12, values[f"tphl{load}"] * 1e12))
print("PASS transistor-level transient measurements: 3 output loads")
