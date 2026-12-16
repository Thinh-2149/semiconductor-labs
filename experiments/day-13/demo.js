const $ = selector => document.querySelector(selector);
const data = {...window.day13Data, labs: JSON.parse($('#page-labs').textContent)};
const labs = data.labs;
const operations = ['ADD', 'SUB', 'AND', 'OR', 'XOR', 'NOT', 'SHL', 'SHR'];
const cases = [[7,9,0],[15,1,0],[8,7,1],[0,1,1],[9,6,4],[8,0,7],[4,4,1],[7,1,0]];
const bits = n => n.toString(2).padStart(4,'0');
const hex = n => n.toString(16).toUpperCase();
const button = (key, value, label, active=false) =>
  `<button type="button" data-${key}="${value}" aria-pressed="${active}">${label}</button>`;
const lookup = (a,b,op) => data.rows[op*256+a*16+b];
let active = labs.length === 1 ? 0 : -1;
let choice = 0;
let probe = 0;
let inputs = [9,6];

function result(a,b,op) {
  const [, , , y,c,v,z] = lookup(a,b,op);
  return `${operations[op]} · ${hex(a)}, ${hex(b)} → ${hex(y)} · C${c} V${v} Z${z}`;
}

function trace(a,b,op) {
  const operand = op === 1 ? b ^ 15 : b;
  const p = a ^ operand;
  const g = a & operand;
  const carries = [op === 1 ? 1 : 0];
  for (let i=0; i<4; i++) carries.push((g>>i&1)|((p>>i&1)&carries[i]));
  return {p,g,carries};
}

function presets(labels) {
  return labels.map(([value,label]) => button('choice',value,label,choice===value)).join('');
}

function fabric(kind, phase) {
  return [0,1,2,3].map(col => {
    const span = 2**phase;
    if (!phase) return [col,col];
    if (kind==='sklansky') return [Math.floor(col/span)*span,col];
    return [Math.max(0,col-span+1),col];
  });
}

const views = [
  () => {
    const [a,b,op] = choice===0 ? [6,9,0] : cases[choice];
    const {p,g,carries:c} = trace(a,b,op);
    const skip = (p>>probe&3)===3;
    return `<div class="switchyard"><aside><h2>Đường carry</h2>${presets([[0,'Hai khối truyền'],[1,'Carry sinh ở bit thấp'],[2,'Đổi sang SUB']])}</aside><div class="track">
      ${[0,2].map(i=>`<button type="button" class="track-block" data-probe="${i}" aria-pressed="${probe===i}"><strong>Bit ${i}–${i+1}</strong><span class="${(p>>i&3)===3?'on':''}">${(p>>i&3)===3?'Nhánh tắt':'Full adder'}</span><small>C${i}=${c[i]} → C${i+2}=${c[i+2]}</small></button>`).join('')}
      <p class="probe-detail">Khối ${probe}–${probe+1} · P=${bits(p>>probe&3).slice(-2)} · G=${bits(g>>probe&3).slice(-2)}<br>${skip?'C đầu ra lấy thẳng từ C đầu vào.':`Carry qua hai tầng: ${c[probe]} → ${c[probe+1]} → ${c[probe+2]}.`}</p>
      <output id="answer">${result(a,b,op)}</output></div></div>`;
  },
  () => {
    const [a,b]=[[7,9],[15,1],[4,4]][choice];
    const {carries:c}=trace(a,b,0);
    const high=(a>>2)+(b>>2);
    return `<div class="fork"><div class="fork-head">Carry khối thấp <strong>${c[2]}</strong>${presets([[0,'7 + 9'],[1,'F + 1'],[2,'4 + 4']])}</div><div class="paths">
      ${[0,1].map(n=>`<div class="path ${n===c[2]?'selected':''}"><span>Giả định C2 = ${n}</span><b>${bits(high+n).slice(-3)}</b><small>${n===c[2]?'MUX chọn nhánh này':'Tính song song'}</small></div>`).join('')}
      </div><output id="answer">${result(a,b,0)}</output></div>`;
  },
  () => {
    const {p,g}=trace(7,9,0);
    const spans=fabric('kogge',choice);
    const [lo,hi]=spans[probe];
    const rangeMask=(1<<(hi-lo+1))-1;
    const groupP=Number(((p>>lo)&rangeMask)===rangeMask);
    let groupG=0;
    for(let bit=lo;bit<=hi;bit++) groupG=(g>>bit&1)|((p>>bit&1)&groupG);
    return `<div class="fabric"><h2>Mạng Kogge–Stone</h2><div class="scopehead">${presets([[0,'Bit riêng'],[1,'Ghép khoảng 1'],[2,'Ghép khoảng 2']])}</div><div class="mesh">
      ${spans.map(([left,right],i)=>`<button type="button" data-probe="${i}" aria-pressed="${probe===i}" style="--s:${right-left+1}"><b>${right}:${left}</b><small>Nút ${i}</small></button>`).join('')}
      </div><p class="probe-detail">Nút ${probe} gom bit ${hi}:${lo} · P nhóm = ${groupP} · G nhóm = ${groupG}</p><output id="answer">Tầng ${choice} · P ${bits(p)} · G ${bits(g)} · ${result(7,9,0)}</output></div>`;
  },
  () => {
    const edges = choice===0 ? [[],[],[],[]] : choice===1 ? [[1],[],[3],[]] : [[],[2,3],[],[]];
    return `<div class="broadcast"><div><h2>Ai nhận prefix?</h2><div class="dial">${presets([[0,'Nguồn'],[1,'Phát trong cặp'],[2,'Phát giữa hai cặp']])}</div><output id="answer">Tầng ${choice} · Fan-out cực đại ${Math.max(...edges.map(xs=>xs.length))}</output></div><ol>
      ${edges.map((targets,i)=>`<li><b>${i}</b><span>${targets.length?'→ '+targets.join(' · '):'Giữ prefix'}</span></li>`).join('')}</ol></div>`;
  },
  () => {
    const [a,b,op]=cases[choice===2?3:choice];
    const {p,g,carries:c}=trace(a,b,op);
    const bit=probe-1;
    const explanation=probe===0 ? `C0 = ${c[0]} do opcode ${operations[op]} đặt.` : probe%2 ?
      `C${probe} = G${bit} OR (P${bit} AND C${bit}) = ${g>>bit&1} OR (${p>>bit&1} AND ${c[bit]}) = ${c[probe]}.` :
      `C${probe} là carry tại biên khối ${probe-2}–${probe-1}, tính bằng prefix trên các cặp bit.`;
    return `<div class="stations"><div class="station-buttons">${presets([[0,'7 + 9'],[1,'F + 1'],[2,'0 − 1']])}</div><ol>
      ${c.map((value,i)=>`<li class="${i%2?'local':'hub'}"><button type="button" data-probe="${i}" aria-pressed="${probe===i}"><small>${i===0?'Vào':i%2?'Tính tại chỗ':'Prefix'}</small><b>${value}</b><span>C${i}</span></button></li>`).join('')}
      </ol><p class="probe-detail">${explanation}</p><output id="answer">${result(a,b,op)}</output></div>`;
  },
  () => {
    const [a,b]=[[7,9],[15,0],[15,15]][choice];
    const high=(a>>2)+(b>>2);
    const {carries:c}=trace(a,b,0);
    return `<div class="odometer"><div class="wheels"><div><span>Tạm tính</span><b>${bits(high).slice(-3)}</b></div><div class="step">+ ${c[2]}</div><div><span>Sau hiệu chỉnh</span><b>${bits(high+c[2]).slice(-3)}</b></div></div><div>${presets([[0,'Carry đến khối cao'],[1,'Không có carry vào'],[2,'Cả hai toán hạng tối đa']])}</div><output id="answer">${result(a,b,0)}</output></div>`;
  },
  () => {
    const a=choice;
    return `<div class="sum-grid"><div><h2>Chọn một hàng A</h2><div class="row-picker">${Array.from({length:16},(_,i)=>button('choice',i,hex(i),i===a)).join('')}</div></div><div class="matrix" aria-label="Giá trị tổng thấp ứng với từng B">${Array.from({length:16},(_,b)=>{const r=lookup(a,b,0);return `<div class="${r[4]?'carry':''}"><small>B=${hex(b)}</small><strong>${hex(r[3])}</strong></div>`}).join('')}</div><output id="answer">Hàng A=${hex(a)} · ${16-Array.from({length:16},(_,b)=>lookup(a,b,0)[4]).filter(x=>!x).length} ca có carry</output></div>`;
  },
  () => {
    const [a,b]=[[8,7],[4,4],[0,1]][choice];
    const [, , , y,c] = lookup(a,b,1);
    return `<div class="balance"><div class="balance-beam" style="--tilt:${a>b?'-8deg':a<b?'8deg':'0deg'}"><div>A <b>${hex(a)}</b></div><div>B <b>${hex(b)}</b></div></div><div class="stand"></div><div>${presets([[0,'A > B'],[1,'A = B'],[2,'A < B']])}</div><output id="answer">Hiệu ${hex(y)} · ${c?'Không mượn bit':'Có mượn bit'} (C=${c})</output></div>`;
  },
  () => {
    const op=choice+2, [a,b]=inputs;
    const y=lookup(a,b,op)[3];
    const bank=(label,val,index)=>`<div class="bitbank"><strong>${label}</strong>${[...bits(val)].map((bit,i)=>index===2?
      `<span class="${bit==='1'?'lit':''}">${bit}</span>`:
      `<button type="button" data-bit="${index*4+3-i}" aria-label="${label}, bit ${3-i}" aria-pressed="${bit==='1'}">${bit}</button>`).join('')}</div>`;
    return `<div class="patch"><nav>${presets(operations.slice(2).map((label,i)=>[i,label]))}</nav><div class="bitbanks"><p class="probe-detail">Bấm bit A hoặc B để đổi đầu vào. Hàng Y đọc từ trace RTL.</p>${bank('A',a,0)}${bank('B',b,1)}${bank('Y',y,2)}</div><output id="answer">${result(a,b,op)}</output></div>`;
  },
  () => {
    const [a,b,op]=cases[[7,6,3,1][choice]];
    const [, , , y,c,v,z]=lookup(a,b,op);
    return `<div class="status"><div class="signals">${[['V','Overflow',v],['Z','Zero',z],['C','Carry / no borrow',c]].map(([s,label,val])=>`<div class="${val?'lit':''}"><b>${s}</b><strong>${val}</strong><small>${label}</small></div>`).join('')}</div>
      <output id="answer">${operations[op]} · ${hex(a)}, ${hex(b)} → ${hex(y)} · V${v} Z${z} C${c}</output><div class="scenario">${presets([[0,'Tràn số có dấu'],[1,'Kết quả 0'],[2,'Phép trừ có mượn'],[3,'Carry khi cộng']])}</div></div>`;
  }
];

function render() {
  const lab = labs[active];
  document.body.dataset.lab = lab?.id ?? 'home';
  $('#home').hidden = Boolean(lab);
  $('#demo').hidden = !lab;
  if (!lab) return;
  $('#title').textContent = lab.title;
  $('#description').textContent = lab.description;
  $('#panel').innerHTML = views[lab.id]();
  const peer = labs.findIndex(candidate=>candidate.id===(lab.id^1));
  $('#pair').innerHTML = peer<0 ? `<a href="${lab.pair}">Bài cùng cặp ↗</a>` : button('open',peer,labs[peer].title+' ↗');
  const gates = width => Object.values(data.metrics[width][lab.id].gates).reduce((a,b)=>a+b,0);
  const evidence = lab.id<6 ? `Yosys generic, bỏ qua ABC · 4-bit ${gates(4)} cổng · 8-bit ${gates(8)} cổng` :
    'Yosys SAT · 6/6 biến thể đạt ở cả 4 bit và 8 bit';
  $('#evidence').textContent = evidence;
}

$('#catalog').innerHTML = labs.map((lab,i)=>`<article class="catalog-${lab.id}">${button('open',i,lab.title)}<p>${lab.short}</p></article>`).join('');
$('#back').hidden = labs.length === 1;
document.addEventListener('click',event=>{
  const control = event.target.closest('button');
  if (!control) return;
  const {open,choice:next,probe:point,bit,download} = control.dataset;
  if (open !== undefined) {
    active = +open;
    choice = 0;
    probe = 0;
    inputs = [9,6];
    render();
    (active<0 ? $('#home h1') : $('#title')).focus();
    scrollTo(0,0);
  }
  if (next !== undefined) {
    choice = +next;
    render();
    $(`[data-choice="${next}"]`).focus({preventScroll:true});
  }
  if (point !== undefined) {
    probe = +point;
    render();
    $(`[data-probe="${point}"]`).focus({preventScroll:true});
  }
  if (bit !== undefined) {
    inputs[Math.floor(+bit/4)] ^= 1 << (+bit%4);
    render();
    $(`[data-bit="${bit}"]`).focus({preventScroll:true});
  }
  if (download !== undefined) {
    const source = data.sources[labs[active].id];
    const payload = source[download];
    const link = document.createElement('a');
    link.href = URL.createObjectURL(new Blob([payload],{type:'text/plain'}));
    link.download = download==='rtl'?source.filename:'equivalence.ys';
    link.click();
    setTimeout(()=>URL.revokeObjectURL(link.href),2000);
  }
});
render();
