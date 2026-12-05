import { readFileSync, writeFileSync } from "node:fs";

const [dataPath, outputPath] = process.argv.slice(2);
if (!dataPath || !outputPath) throw new Error("Usage: node build-review.mjs data.json review.html");
const labs = JSON.parse(readFileSync(dataPath, "utf8"));
const embedded = JSON.stringify(labs).replaceAll("<", "\\u003c");
writeFileSync(outputPath, `<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Semiconductor Experiments Review</title>
<style>
:root{color-scheme:dark;--ink:#edf6fa;--dim:#adc1cd;--edge:#304958;--accent:#77e7c4}
*{box-sizing:border-box}body{margin:0;background:#0e1d27;color:var(--ink);font:16px/1.55 system-ui,sans-serif}
header{border-bottom:1px solid var(--edge);position:sticky;top:0;background:#0e1d27;z-index:1}
.banner{max-width:70rem;margin:auto;display:flex;align-items:center;gap:.7rem;padding:.75rem 1rem}
.mark{padding:.2rem .55rem;border:1px solid var(--accent);border-radius:.4rem;color:var(--accent);font-weight:bold}
.banner>a{margin-left:auto;white-space:nowrap}a{color:var(--accent)}main{max-width:70rem;margin:auto;padding:1.4rem 1rem}
h1{font-size:clamp(1.5rem,4vw,3rem);margin:.6rem 0}p{margin:.6rem 0;color:var(--dim)}
nav{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,15rem),1fr));gap:.55rem;margin:1rem 0}
button{color:inherit;background:#17313f;border:1px solid var(--edge);border-radius:.5rem;padding:.55rem .75rem;text-align:left;font:inherit;cursor:pointer}
button[aria-pressed="true"]{color:var(--accent);border-color:var(--accent)}button:focus-visible,a:focus-visible{outline:2px solid white;outline-offset:3px}
fieldset{border:0;padding:0;margin:0 0 .8rem}legend{margin:.7rem 0 .4rem}.settings{display:flex;flex-wrap:wrap;gap:.5rem}
figure{margin:1rem 0;background:#122632;border:1px solid var(--edge);border-radius:.75rem;padding:.65rem;max-width:52rem}
svg{display:block;width:100%;height:auto}.observation{color:var(--ink);font-weight:650}.axis-label{fill:#c3d6df}
</style></head><body>
<header><div class="banner"><span class="mark" aria-hidden="true">T</span><strong id="brand"></strong><a id="source">Source ↗</a></div></header>
<main><nav id="labs" aria-label="All six experiments"></nav><h1 id="title"></h1><p id="method"></p>
<fieldset><legend>Experiment settings</legend><div class="settings" id="settings"></div></fieldset>
<figure><svg id="graph" viewBox="0 0 600 390" role="img"></svg><figcaption class="observation" id="result" aria-live="polite"></figcaption></figure>
<p><a href="data/data.json">Download model data</a> · <a href="data/cmos-delay.csv">Measured ngspice CMOS delays</a> · <a href="data/cmos-transient.txt">Download SPICE waveforms</a></p></main><script>
const labs = ${embedded};
const colors = ["#77e7c4","#ffb889","#aed8ff","#f0bded","#f4da88","#b7de92"];
const el = id => document.getElementById(id);
const NS = "http://www.w3.org/2000/svg";
function svgNode(name, attrs, label) {
  const node = document.createElementNS(NS,name);
  Object.entries(attrs).forEach(([key,value]) => node.setAttribute(key,value));
  if (label !== undefined) node.textContent = label;
  el("graph").append(node);
}
function button(title, current, activate) {
  const key = document.createElement("button");
  key.type = "button";
  key.textContent = title;
  key.setAttribute("aria-pressed", String(current));
  key.addEventListener("click",activate);
  return key;
}
function show(labId, sampleId) {
  const lab = labs[labId];
  const scenario = lab.scenarios[sampleId];
  const accent = colors[labId];
  document.documentElement.style.setProperty("--accent",accent);
  el("brand").textContent = lab.title;
  el("title").textContent = lab.title;
  document.title = lab.title + " · Review";
  el("method").textContent = lab.method;
  el("source").href = "https://github.com/Thinh-2149/semiconductor-labs/tree/main/labs/" + lab.id;
  el("labs").replaceChildren(...labs.map((entry,i) => button(entry.title, labId===i, () => show(i,0))));
  el("settings").replaceChildren(...lab.scenarios.map((entry,i) => button(entry.name, sampleId===i, () => show(labId,i))));
  el("result").textContent = scenario.observation;
  const values = lab.scenarios.flatMap(entry => entry.points.flatMap(point => point.slice(1)));
  const xMin = scenario.points[0][0], xMax = scenario.points.at(-1)[0];
  const yMin = Math.min(0,...values), yMax = Math.max(...values, yMin + 1e-10);
  const x = value => 94 + 480 * (value-xMin)/(xMax-xMin);
  const y = value => 315 - 280 * (value-yMin)/(yMax-yMin);
  const label = value => new Intl.NumberFormat("en",{maximumSignificantDigits:3}).format(value);
  const graph = el("graph");
  graph.replaceChildren();
  graph.setAttribute("aria-label", lab.title + ", " + scenario.name);
  for (let i=0; i<=4; i++) {
    const xv = xMin+(xMax-xMin)*i/4, yv = yMin+(yMax-yMin)*i/4;
    svgNode("path",{d:"M"+x(xv)+" 35V315M94 "+y(yv)+"H574",stroke:"#304958"});
    svgNode("text",{x:x(xv),y:341,"text-anchor":"middle","font-size":17,class:"axis-label"},label(xv));
    svgNode("text",{x:82,y:y(yv)+5,"text-anchor":"end","font-size":17,class:"axis-label"},label(yv));
  }
  svgNode("text",{x:334,y:371,"text-anchor":"middle","font-size":18,class:"axis-label"},lab.x);
  svgNode("text",{x:25,y:176,transform:"rotate(-90 25 176)","text-anchor":"middle","font-size":18,class:"axis-label"},lab.y);
  [1,2].slice(0,scenario.points[0].length-1).forEach((column,i) => {
    const coordinates = scenario.points.map(point => x(point[0]).toFixed(2)+","+y(point[column]).toFixed(2)).join(" ");
    svgNode("polyline",{points:coordinates, fill:"none", stroke:i ? "#a6bafd" : accent, "stroke-width":3.5});
  });
  if (scenario.points[0].length === 3) {
    svgNode("text",{x:557,y:52,"text-anchor":"end","font-size":16,fill:accent},"Rising output");
    svgNode("text",{x:557,y:72,"text-anchor":"end","font-size":16,fill:"#a6bafd"},"Falling output");
  }
}
show(0,0);
</script></body></html>`);
