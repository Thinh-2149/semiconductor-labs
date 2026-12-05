import assert from "node:assert/strict";
import { mkdirSync, writeFileSync } from "node:fs";

const range = (count, f) => Array.from({ length: count }, (_, i) => f(i));
const vdd = 1.8;
const limit = (x, minimum, maximum) => Math.min(maximum, Math.max(minimum, x));
const near = (a, b, tolerance = 1e-8) => assert.ok(Math.abs(a - b) <= tolerance, `${a} != ${b}`);
const monotone = (points, direction) => assert.ok(points.every((p, i) => i === 0 || (p[1] - points[i - 1][1]) * direction >= -1e-12));
const thermalVoltage = temperature => 8.617333262e-5 * temperature;
const absoluteTemperature = celsius => celsius + 273.15;

function diode(voltage, celsius) {
  const temperature = absoluteTemperature(celsius);
  const reference = absoluteTemperature(27);
  const saturation = 1e-9 * (temperature / reference) ** 3
    * Math.exp(1.12 / (1.7 * 8.617333262e-5) * (1 / reference - 1 / temperature));
  return saturation * Math.expm1(voltage / (1.7 * thermalVoltage(temperature)));
}

function mosfet(overdrive, drain, beta, lambda = 0.025) {
  if (overdrive <= 0) return 0;
  const effectiveDrain = Math.min(drain, overdrive);
  return beta * (overdrive * effectiveDrain - effectiveDrain ** 2 / 2) * (1 + lambda * drain);
}

function crossing(low, high, difference) {
  for (let i = 0; i < 50; i++) {
    const midpoint = (low + high) / 2;
    if (difference(midpoint) > 0) high = midpoint;
    else low = midpoint;
  }
  return (low + high) / 2;
}

function inverter(input, ratio) {
  return crossing(0, vdd, output => mosfet(input - 0.45, output, 110e-6 / 0.18)
    - mosfet(vdd - input - 0.45, vdd - output, ratio * 55e-6 / 0.18));
}

function ladder(code, error) {
  // The nodes form a four-section passive ladder. Eliminate the lower diagonal and back-substitute.
  const diagonal = [];
  const rhs = [];
  const series = 1 / 10000;
  for (let i = 0; i < 4; i++) {
    const branch = 1 / (20000 * (i === 0 ? 1 + error : 1));
    const neighbours = i === 0 || i === 3 ? 1 : 2;
    let coefficient = branch + neighbours * series + (i === 3 ? 1 / 20000 : 0);
    let drive = branch * (((code >> (3 - i)) & 1) * 1.6);
    if (i > 0) {
      coefficient -= series ** 2 / diagonal[i - 1];
      drive += series * rhs[i - 1] / diagonal[i - 1];
    }
    diagonal.push(coefficient);
    rhs.push(drive);
  }
  let output = 0;
  for (let i = 3; i >= 0; i--) output = (rhs[i] + (i < 3 ? series * output : 0)) / diagonal[i];
  return output;
}

function sar(input, offset, msbError) {
  let code = 0;
  for (let mask = 128; mask > 0; mask >>= 1) {
    const trial = code | mask;
    const dac = (trial + ((trial & 128) ? msbError : 0)) / 256;
    if (dac + offset / 256 <= input + 1e-12) code = trial;
  }
  return code;
}

const series = (name, points, observation, columns) => ({ name, points, observation, columns });
const lab = (id, title, method, x, y, scenarios) => ({ id, title, method, x, y, scenarios });
const labs = [
  lab("diode-iv-sweep", "Diode I–V vs Temperature",
    "Shockley law with a temperature-dependent saturation current. This model excludes series resistance and avalanche breakdown.",
    "Voltage (V)", "Current (µA)", [0, 27, 75].map(t => {
      const points = range(121, i => { const voltage = (i - 60) / 100; return [voltage, diode(voltage, t) * 1e6]; });
      near(diode(0, t), 0);
      assert.ok(diode(-0.1, t) < 0 && diode(0.5, t) > 0);
      monotone(points, 1);
      return series(`${t} °C`, points, `I at +0.55 V: ${(diode(0.55, t) * 1e6).toFixed(3)} µA.`);
    })),
  lab("mosfet-curve-tracer", "NMOS Output Characteristics",
    "Level-1 square-law calculation with channel-length modulation, W/L = 10, Vth = 0.45 V, and KP = 110 µA/V². Subthreshold conduction is omitted.",
    "Drain voltage (V)", "Drain current (µA)", [0.4, 0.8, 1.2].map(gate => {
      const points = range(91, i => [i / 50, mosfet(gate - 0.45, i / 50, 0.0011) * 1e6]);
      near(points[0][1], 0);
      monotone(points, 1);
      if (gate <= 0.45) near(points.at(-1)[1], 0);
      else assert.ok(points.at(-1)[1] > 0);
      return series(`VGS = ${gate} V`, points, `Ideal saturation starts near VDS = ${Math.max(0, gate - 0.45).toFixed(2)} V for a conducting channel.`);
    })),
  lab("cmos-inverter", "CMOS Inverter Sizing",
    "Level-1 DC calculation using equal channel lengths, matched threshold magnitudes, and the NMOS and PMOS KP values in the original netlist.",
    "Input voltage (V)", "Output voltage (V)", [1, 2, 4].map(ratio => {
      const points = range(181, i => [i / 100, inverter(i / 100, ratio)]);
      const trip = crossing(0, vdd, input => input - inverter(input, ratio));
      near(points[0][1], vdd);
      near(points.at(-1)[1], 0);
      monotone(points, -1);
      return series(`Wp/Wn = ${ratio}`, points, `Vin = Vout near ${trip.toFixed(3)} V.`, { trip_V: trip });
    })),
  lab("cmos-inverter", "CMOS Inverter Load and Delay",
    "First-order RC estimate with step inputs and fixed, unequal pull-up/pull-down resistances. The separate ngspice deck measures transistor-level delays.",
    "Time after input edge (ns)", "Output voltage (V)", [10, 30, 90].map(load => {
      const rise = 5 * load / 1000;
      const fall = 3 * load / 1000;
      const points = range(121, i => {
        const t = 2 * i / 120;
        return [t, vdd * (1 - Math.exp(-t / rise)), vdd * Math.exp(-t / fall)];
      });
      near(points[0][1], 0);
      near(points[0][2], vdd);
      monotone(points, 1);
      monotone(points.map(p => [p[0], p[2]]), -1);
      return series(`CL = ${load} fF`, points,
        `50% propagation delay: rise ${(rise * Math.log(2) * 1000).toFixed(1)} ps, fall ${(fall * Math.log(2) * 1000).toFixed(1)} ps.`,
        { tpLH_ps: rise * Math.log(2) * 1000, tpHL_ps: fall * Math.log(2) * 1000 });
    })),
  lab("r2r-ladder-dac", "R–2R DAC MSB-Branch Mismatch",
    "A 4-bit passive ladder with a 1.6 V reference. Solve node voltages with nominal resistors and two deviations in the MSB branch.",
    "Input code", "Output voltage (V)", [-0.1, 0, 0.1].map(error => {
      const points = range(16, code => [code, ladder(code, error)]);
      near(points[0][1], 0);
      if (error === 0) points.forEach(([code, output]) => near(output, code * 0.1));
      const step = points[8][1] - points[7][1];
      return series(`MSB branch ${Math.round(error * 100)}%`, points,
        `Code 7 → 8 step: ${(step * 1000).toFixed(2)} mV. ${step > 0 ? "Monotonic at midscale." : "Midscale reversal."}`,
        { midscaleStep_V: step });
    })),
  lab("sar-adc-linearity", "SAR ADC Offset and MSB Weight",
    "Behavioral 8-bit SAR with an ideal comparator and additive comparator offset or first-bit DAC mismatch. The converter outputs an integer code.",
    "Input (ideal LSB)", "Code error (LSB)", [[0, 0, "Ideal"], [2, 0, "+2 LSB offset"], [0, 6, "+6 LSB MSB weight"]].map(([offset, msb, name]) => {
      const codes = range(256, i => sar(i / 256, offset, msb));
      if (offset === 0 && msb === 0) codes.forEach((code, i) => near(code, i));
      if (offset) codes.forEach((code, i) => near(code, limit(i - offset, 0, 255)));
      if (msb) {
        near(codes[127], 127);
        near(codes[128], 127);
        near(codes[134], 128);
      }
      monotone(codes.map((code, i) => [i, code]), 1);
      return series(name, codes.map((code, i) => [i, code - i]),
        `Code at the ideal midscale input: ${codes[128]}. Maximum observed absolute error: ${Math.max(...codes.map((code, i) => Math.abs(code - i)))} LSB.`);
    })),
];

assert.ok(diode(0.55, 75) > diode(0.55, 27) && diode(0.55, 27) > diode(0.55, 0));
assert.ok(labs[2].scenarios[0].columns.trip_V < labs[2].scenarios[1].columns.trip_V);
assert.ok(labs[2].scenarios[1].columns.trip_V < labs[2].scenarios[2].columns.trip_V);
for (let i = 1; i < 3; i++) {
  assert.ok(labs[3].scenarios[i].columns.tpLH_ps > labs[3].scenarios[i - 1].columns.tpLH_ps);
  assert.ok(labs[3].scenarios[i].columns.tpHL_ps > labs[3].scenarios[i - 1].columns.tpHL_ps);
}
assert.ok(labs[4].scenarios[0].columns.midscaleStep_V > 0.1);
assert.ok(labs[4].scenarios[2].columns.midscaleStep_V < 0.1);

const directory = process.argv[2] ?? "build/experiments";
mkdirSync(directory, { recursive: true });
writeFileSync(`${directory}/data.json`, JSON.stringify(labs, null, 2) + "\n");
for (const [index, entry] of labs.entries()) {
  const secondary = index === 3 ? ",falling_output_V" : "";
  const rows = [`scenario,${entry.x},${entry.y}${secondary}`];
  for (const scenario of entry.scenarios) {
    for (const point of scenario.points) rows.push([`"${scenario.name}"`, ...point].join(","));
  }
  writeFileSync(`${directory}/${String(index + 1).padStart(2, "0")}-${entry.id}.csv`, rows.join("\n") + "\n");
  console.log(`PASS ${entry.title}: ${entry.scenarios.length} scenarios`);
}
