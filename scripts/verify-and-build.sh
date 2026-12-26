#!/usr/bin/env bash
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$root"
mkdir -p build/verification _site/demo
cp site/index.html _site/index.html
cp site/demo/index.html _site/demo/index.html
touch _site/.nojekyll

for lab in labs/*/; do
  slug="$(basename "$lab")"
  out="$root/build/verification/$slug"
  mkdir -p "$out"
  if [[ "$slug" == sar-adc-controller ]]; then
    (cd "$lab" && bash verify.sh)
    cp "$lab"/build/{simulation.log,synthesis.log,trace.vcd,samples.csv,netlist.json} "$out/"
    mkdir -p _site/sar-adc-controller
    cp -a "$lab"/dist/. _site/sar-adc-controller/
    continue
  fi
  iverilog -g2012 -s experiment -o "$out/reference.vvp" "$lab/reference.sv"
  (cd "$out" && vvp reference.vvp | tee rtl-run.log && grep -Fx CHECK_OK rtl-run.log)
  rm "$out/reference.vvp"
  if [[ -f "$lab/reference.cir" ]]; then
    awk 'tolower($0) ~ /^[[:space:]]*[.]endc[[:space:]]*$/ { print "quit" } { print }' "$lab/reference.cir" > "$out/run.cir"
    (cd "$out" && ngspice -b run.cir > spice-run.log 2>&1)
    test -s "$out/samples.txt"
  fi
done
# The retained SAR demo was built from the original lab; update its source link.
find _site/sar-adc-controller -type f \( -name '*.html' -o -name '*.js' \) -exec sed -i \
  's|https://github.com/Thinh-2149/sar-adc-controller|https://github.com/Thinh-2149/semiconductor-labs/tree/main/labs/sar-adc-controller|g' {} +

# Publish the six engineering experiments from the same data used in CI.
engineering="$root/build/verification/engineering"
node experiments/sweeps.mjs "$engineering"
mkdir -p _site/experiments/data
node experiments/verify-exhibit.cjs "$engineering/data.json"
cp experiments/exhibit.html _site/experiments/index.html
(cd "$engineering" && ngspice -b "$root/experiments/cmos-transient.cir" > cmos-transient.log 2>&1)
test -s "$engineering/cmos-transient.txt"
python3 experiments/verify-transient.py "$engineering/cmos-transient.log" "$engineering/cmos-delay.csv"
cp "$engineering"/*.csv "$engineering"/data.json "$engineering"/cmos-transient.txt _site/experiments/data/


# Verify and build the three independent 4-bit ALU Day 9 exhibits.
for lab in labs/alu-physical-design/day-09/*/site; do
  slug="$(basename "$(dirname "$lab")")"
  out="$root/build/verification/alu-day-09/$slug"
  route="$root/_site/alu-physical-design/day-09/$slug"
  mkdir -p "$out" "$route"
  (
    cd "$(dirname "$lab")"
    iverilog -g2012 -s tb -o "$out/simulation" rtl.sv test.sv
    vvp "$out/simulation" > "$out/simulation.log"
    grep -E "^PASS $slug: [0-9]+ vectors$" "$out/simulation.log"
    { head -n 1 day09-vectors.csv; sed -n 's/^ROW //p' "$out/simulation.log"; } > "$out/vectors.csv"
    diff -u day09-vectors.csv "$out/vectors.csv"
    yosys -p 'read_verilog -sv rtl.sv; synth -top lab -noabc; check -assert; stat' > "$out/synthesis.log"
    cp trace.vcd "$out/"
    cp site/index.html "$route/"
  )
done

# Rerun the ten Day 11 device and CMOS studies and retain raw and derived artifacts.
DAY11_OUTPUT="$root/build/verification/day-11" python3 "$root/experiments/day-11/run.py"
python3 "$root/experiments/day-11/check-release.py" "$root/build/verification/day-11/manifest.json"
mkdir -p _site/experiments/day-11
cp experiments/day-11/index.html _site/experiments/day-11/
for folder in experiments/day-11/*/; do
  test -f "$folder/index.html" || continue
  route="_site/experiments/day-11/$(basename "$folder")"
  mkdir -p "$route"
  cp "$folder/index.html" "$route/"
done

# Verify the Day 12 SPICE studies and SAR decision models.
DAY12_OUTPUT="$root/build/verification/day-12" python3 "$root/experiments/day-12/run.py"
python3 "$root/experiments/day-12/check-release.py" "$root/build/verification/day-12/manifest.json"
mkdir -p _site/experiments/day-12
cp experiments/day-12/index.html _site/experiments/day-12/
for folder in experiments/day-12/*/; do
  test -f "$folder/index.html" || continue
  route="_site/experiments/day-12/$(basename "$folder")"
  mkdir -p "$route"
  cp "$folder/index.html" "$route/"
done

# Verify six Day 13 ALU variants and their four equivalence suites.
day13="$root/experiments/day-13"
day13_results="$root/build/verification/day-13"
PYTHONDONTWRITEBYTECODE=1 python3 "$day13/verify.py" --yosys yosys --output "$day13_results"
python3 "$day13/check-release.py" "$day13_results"
mkdir -p _site/experiments/day-13
cp "$day13/index.html" "$day13/demo.css" "$day13/demo.js" "$day13/demo-data.js" _site/experiments/day-13/
for folder in "$day13"/*/; do
  test -f "$folder/index.html" || continue
  route="_site/experiments/day-13/$(basename "$folder")"
  mkdir -p "$route"
  cp "$folder/index.html" "$route/"
done

# Day 15: rerun 30 SPICE decks and publish the approved replay data.
day15="$root/experiments/day-15"
DAY15_OUTPUT="$root/build/verification/day-15" python3 "$day15/verify.py" | tee build/verification/day-15.log
dest="$root/_site/experiments/day-15"
mkdir -p "$dest"
cp "$day15"/{index.html,demo.css,demo.js,demo-data.js} "$dest/"
for page in "$day15"/*/index.html; do
  sub=$(basename "$(dirname "$page")")
  mkdir -p "$dest/$sub"
  cp "$page" "$dest/$sub/"
done

# Day 16: simulate the 30 sensor cases and publish their approved interactive traces.
day16="$root/experiments/day-16"
DAY16_OUTPUT="$root/build/verification/day-16" python3 "$day16/verify.py" | tee build/verification/day-16.log
dest="$root/_site/experiments/day-16"
mkdir -p "$dest"
cp "$day16"/{index.html,demo.css,demo.js,demo-data.js} "$dest/"
for page in "$day16"/*/index.html; do
  sub=$(basename "$(dirname "$page")")
  mkdir -p "$dest/$sub"
  cp "$page" "$dest/$sub/"
done

# Day 17: verify each RTL design and reproduce the approved interactive pages.
day17="$root/experiments/day-17"
proof="$root/build/verification/day-17"
dest="$root/_site/experiments/day-17"
mkdir -p "$proof" "$dest"
python3 "$day17/run.py" | tee "$proof/checks.log"
python3 "$day17/build.py"
cp "$day17/deliverables/Day-17-Signal-Studio.html" "$dest/index.html"
for folder in "$day17"/labs/*/; do
  slug=$(basename "$folder")
  mkdir -p "$dest/$slug" "$proof/$slug"
  cp "$folder/demo.html" "$dest/$slug/index.html"
  cp "$folder/demo.html" "$dest/$slug/demo.html"
  cp "$folder"/{actual.csv,waves.vcd,sim.log,synth.log,vectors.txt} "$proof/$slug/"
done

# Days 18 and 19: check full simulations separately from approved browser snapshots.
power="$root/experiments/power18-19"
proof="$root/build/verification/power18-19"
mkdir -p "$proof"
cp -a "$power/." "$proof/"
python3 "$proof/analog.py" | tee "$proof/analog.log"
python3 "$proof/digital.py" | tee "$proof/digital.log"
cmp "$power/day19/data.json" "$proof/day19/data.json"
python3 "$power/build.py"
for day in 18 19; do
  dest="$root/_site/experiments/day-$day"
  mkdir -p "$dest"
  cp "$power/deliverables/Day-$day-"*.html "$dest/index.html"
  for page in "$power/day$day"/*/demo.html; do
    slug=$(basename "$(dirname "$page")")
    mkdir -p "$dest/$slug"
    cp "$page" "$dest/$slug/index.html"
    cp "$page" "$dest/$slug/demo.html"
  done
done

# Verify fresh AC results separately from the approved browser traces.
atlas="$root/experiments/day-20"
proof="$root/build/verification/day-20"
dest="$root/_site/experiments/day-20"
mkdir -p "$proof" "$dest"
cp -a "$atlas/." "$proof/"
python3 "$proof/run.py" | tee "$proof/checks.log"
python3 "$atlas/build.py"
cp "$atlas/deliverables/Day-20-Signal-Atlas.html" "$dest/index.html"
for page in "$atlas"/*/index.html; do
  slug=$(basename "$(dirname "$page")")
  mkdir -p "$dest/$slug"
  cp "$page" "$dest/$slug/index.html"
done

# Day 21: reproduce every displayed pixel and verify the approved pages.
pixel="$root/experiments/day-21"
proof="$root/build/verification/day-21"
dest="$root/_site/experiments/day-21"
mkdir -p "$proof" "$dest"
cp -a "$pixel/." "$proof/"
python3 "$proof/verify.py" | tee "$proof/checks.log"
cmp "$pixel/data.json" "$proof/data.json"
python3 "$pixel/build.py"
cp "$pixel/deliverables/Day-21-Pixel-Works.html" "$dest/index.html"
for page in "$pixel"/labs/*/index.html; do
  slug=$(basename "$(dirname "$page")")
  mkdir -p "$dest/$slug"
  cp "$page" "$dest/$slug/index.html"
done

# Day 22: characterize CMOS cells separately from the approved snapshots.
cells="$root/experiments/day-22"
proof="$root/build/verification/day-22"
dest="$root/_site/experiments/day-22"
mkdir -p "$proof" "$dest"
cp -a "$cells/." "$proof/"
python3 "$proof/run.py" | tee "$proof/checks.log"
python3 "$cells/build.py"
cp "$cells/deliverables/Day-22-Logic-in-Motion.html" "$dest/index.html"
for page in "$cells"/cells/*/index.html; do
  slug=$(basename "$(dirname "$page")")
  mkdir -p "$dest/$slug"
  cp "$page" "$dest/$slug/index.html"
done

# Day 23: verify all wafer test kernels and reproduce the approved traces.
wafer="$root/experiments/day-23"
proof="$root/build/verification/day-23"
dest="$root/_site/experiments/day-23"
mkdir -p "$proof" "$dest"
cp -a "$wafer/." "$proof/"
python3 "$proof/run.py" | tee "$proof/checks.log"
cmp "$wafer/data.json" "$proof/data.json"
python3 "$wafer/build.py"
cp "$wafer/deliverables/Day-23-Wafer-Sort.html" "$dest/index.html"
for page in "$wafer"/labs/*/index.html; do
  slug=$(basename "$(dirname "$page")")
  mkdir -p "$dest/$slug"
  cp "$page" "$dest/$slug/index.html"
done
