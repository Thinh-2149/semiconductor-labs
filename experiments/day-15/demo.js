const $ = selector => document.querySelector(selector);
const labs = JSON.parse($('#data').textContent).map(i=>window.motionStudies[i]);
const colors = ['#98f7b0','#e9e97d','#ff997b','#ffaedd','#165c48','#d4b2ff','#ffbe54','#7ae9fb','#2464da','#ff744b'];
const names = ['Gương dòng','Cặp vi sai','Tầng khuếch đại','Liên kết trên chip','Nguồn và mass'];
const num = (v,d=3) => Number(v.toFixed(d)).toLocaleString('vi-VN',{maximumFractionDigits:d});
let current, sample, variant, timer;
const item = () => current.cases[variant];
const rows = () => item().curve;
const nearest = target => rows().reduce((best,row,i)=>Math.abs(row[0]-target)<Math.abs(rows()[best][0]-target)?i:best,0);
const peak = direction => rows().reduce((best,row,i)=>direction*row[1]>direction*rows()[best][1]?i:best,0);
const buttons = labels => labels.map((label,i)=>'<button data-jump="'+i+'">'+label+'</button>').join('');
const jumps = [
  ['Vout 0,1 V','Vout 1,2 V'],['Đến ngưỡng 99%','Đến vùng ổn định'],['Nghiêng trái','Cân bằng','Nghiêng phải'],
  ['Cổng thấp','Mốc 95%'],['Vin 0,8 V','Vin 1,5 V'],['Trước điểm đo','Tại 0,8 V','Sau điểm đo'],
  ['Đầu cạnh','Qua 50%'],['Đỉnh dương','Đỉnh âm'],['Tải bật','Sụt sâu nhất','Hồi phục'],['Dòng tăng','Dòng giảm']
];
function markers(){
  const v=item().value;
  switch(current.id){
    case 0:return [.1,1.2];
    case 1:return [v,1.2];
    case 2:return [300,0,-300];
    case 3:return [.4,v];
    case 4:return [.8,1.5];
    case 5:return [.795,.8,.805];
    case 6:return [1,1.01+v/1000];
    case 7:return [rows()[peak(1)][0],rows()[peak(-1)][0]];
    case 8:return [1.1,rows()[peak(1)][0],7.8];
    case 9:return [1.25,3.75];
  }
}
function selectCase(index){
  stop();
  variant=index;$('#deck').textContent=item().deck;
  sample=nearest(markers()[[1,0,1,1,1,1,1,0,1,0][current.id]]);
  $('#options').innerHTML=current.cases.map((c,i)=>'<button data-case="'+i+'" aria-pressed="'+(i===index)+'">'+num(c.x)+' '+current.unit+'</button>').join('');
  $('#metric').textContent=num(item().value)+' '+current.scale;
  $('#range').max=rows().length-1;
  draw();
}
function openLab(index){
  stop();
  current=labs[index];
  $('#home').hidden=!!current;
  $('#demo').hidden=!current;
  if(!current){document.body.removeAttribute('data-design');return;}
  const id=current.id;tip.textContent=hints[id];
  document.body.dataset.design=id;
  document.body.style.setProperty('--accent',colors[id]);
  $('#title').textContent=current.title;
  $('#intro').textContent=current.note;
  $('#family').textContent=names[Math.floor(id/2)];
  $('#control').textContent=current.control;
  $('#metric-label').textContent=current.metric;
  $('#marks').innerHTML=buttons(jumps[id]);
  $('#range').setAttribute('aria-label',current.axis);
  $('#axis').textContent=current.axis;
  $('#pair').innerHTML=labs.length===1?'<a href="'+current.pair+'">Bài cùng cặp ↗</a>':'<button data-open="'+(id^1)+'">'+labs[id^1].title+' ↗</button>';
  $('#back').hidden=labs.length===1;
  $('#caption').textContent=['Dòng ra so với dòng chuẩn 40 µA','Đường chấm đánh dấu 99% dòng chuẩn','Hai nhánh cùng chia một nguồn dòng','Chiều cao cột biểu diễn dòng đuôi','Độ chênh giữa hai mức là VGS','Đường tiếp tuyến tại Vin = 0,8 V','Cạnh xung đi qua mức 0,9 V','Đường trên là tín hiệu gây nhiễu','Mỗi cột ứng với một giá trị Cdec','Xung hai cực quanh mức mass 0 V'][id];
  selectCase(0);
}
function stop(){
  cancelAnimationFrame(timer);
  timer=null;
  $('#play').textContent='▶ Phát';
}
function start(){
  if(timer){stop();return;}
  const series=rows();
  sample=0;
  const base=series[sample][0], span=series.at(-1)[0]-series[0][0];
  const begin=performance.now();
  $('#play').textContent='Ⅱ Dừng';
  function frame(time){
    const target=base+span*(time-begin)/6500;
    while(sample<series.length-1 && series[sample+1][0]<=target)sample++;
    draw();
    if(sample===series.length-1)stop();
    else timer=requestAnimationFrame(frame);
  }
  timer=requestAnimationFrame(frame);
}
function paint(canvas,lab,caseIndex,cursor,mini=false){
  const ctx=canvas.getContext('2d');
  const w=canvas.clientWidth,h=canvas.clientHeight,ratio=devicePixelRatio;
  if(!w || !h)return;
  if(canvas.width!==Math.round(w*ratio)||canvas.height!==Math.round(h*ratio)){
    canvas.width=Math.round(w*ratio);canvas.height=Math.round(h*ratio);
  }
  ctx.setTransform(ratio,0,0,ratio,0,0);
  ctx.clearRect(0,0,w,h);
  const c=lab.cases[caseIndex],series=c.curve;
  const [x,y]=series[cursor],id=lab.id;
  const accent=colors[id], ink=[4,8].includes(id)?'#102f38':'#faf6ee';
  const phase=(clock*.78)%1;
  const halo=(a,b,col=accent)=>{dot(a,b,(mini?4:8)*(1+phase),col+'35');dot(a,b,mini?2:4,col)};
  ctx.shadowColor=accent;ctx.shadowBlur=mini?3:6;
  const muted=ink+'38';
  const pad=mini?6:24;
  function line(points,color=accent,size=2,dotted=false){
    ctx.strokeStyle=color;ctx.lineWidth=size;ctx.setLineDash(dotted?[4,5]:[]);ctx.beginPath();
    points.forEach(([a,b],i)=>i?ctx.lineTo(a,b):ctx.moveTo(a,b));ctx.stroke();ctx.setLineDash([]);
  }
  function box(a,b,width,height,color){
    ctx.fillStyle=color;ctx.fillRect(a,b,width,height);
  }
  function dot(a,b,r,color=accent){
    ctx.beginPath();ctx.arc(a,b,r,0,2*Math.PI);ctx.fillStyle=color;ctx.fill();
  }
  function label(text,a,b,size=13,color=ink){
    if(mini)return;
    ctx.fillStyle=color;ctx.textAlign='center';ctx.font='600 '+size+'px Consolas,monospace';ctx.fillText(text,a,b);
  }
  const first=series[0][0],last=series.at(-1)[0];
  const X=t=>pad+(w-2*pad)*(t-first)/(last-first);
  function graph(low,high,top=.12,bottom=.84){
    const Y=v=>h*(bottom-(bottom-top)*(v-low)/(high-low));
    for(let i=0;i<=4;i++)line([[pad,h*(top+(bottom-top)*i/4)],[w-pad,h*(top+(bottom-top)*i/4)]],muted,1,true);
    line(series.map(([t,v])=>[X(t),Y(v)]),accent,mini?1.5:2.6);
    line([[X(x),top*h],[X(x),bottom*h]],ink+'88',1,true);
    dot(X(x),Y(y),mini?3:5,ink);
    label(num(first),pad,h*bottom+18,11);
    label(num(last),w-pad,h*bottom+18,11);
    ctx.shadowBlur=9;halo(X(x),Y(y),id===9&&y<0?'#8dd9ff':accent);
    ctx.shadowBlur=0;
    return Y;
  }
  if(id===0){
    [40,y].forEach((value,i)=>{
      const a=w*(i?.71:.29),height=h*.6*value/80;
      box(a-w*.11,h*.16,w*.22,h*.6,muted);
      box(a-w*.11,h*.76-height,w*.22,height,i?accent:'#e1e6ed');
      for(let j=0;j<Math.round(value/4);j++){
        dot(a+w*.078*Math.sin(2.4*j),h*.76-height*((clock*.55+j*.618)%1),mini?1.4:3,'#145638');
      }
      label(i?'OUT':'REF',a,h*.1);label(num(value,1)+' µA',a,h*.88);
    });
    line([[w*.4,h*.35],[w*.6,h*.35]],ink,2,true);
    label('×'+num(y/40,2),w*.5,h*.51);
  }else if(id===1){
    const Y=graph(0,c.x*1.12);
    line([[pad,Y(.99*c.x)],[w-pad,Y(.99*c.x)]],ink,1,true);
    box(X(c.value),h*.12,w-pad-X(c.value),h*.72,'#ffff6820');
    halo(X(c.value),Y(.99*c.x));
    label('99%',w*.79,Y(.99*c.x)-9);
  }else if(id===2){
    const split=y/c.x;
    const left=w*.2,right=w*.8;
    line([[w/2,h*.82],[w/2,h*.51],[left,h*.32],[left,h*.18]],accent,3+18*split);
    line([[w/2,h*.51],[right,h*.32],[right,h*.18]],'#ffd39b',3+18*(1-split));
    for(const [end,share] of [[left,split],[right,1-split]]){
      const n=Math.round(share*16);
      for(let j=0;j<n;j++){
        const q=(clock*.62+j/n)%1, u=Math.min(1,Math.max(0,(q-.2)/.45));
        dot(end+(w/2-end)*u,h*(q<.2?.18+.14*q/.2:q<.65?.32+.19*u:.51+.31*(q-.65)/.35),mini?1.5:3,'#582429');
      }
    }
    dot(w/2,h*.51,mini?5:12,ink);
    label(num(y,1)+' µA',left,h*.1);label(num(c.x-y,1)+' µA',right,h*.1);
    label('Itail '+c.x+' µA',w/2,h*.94);
    box(w*.1,h*.66,w*.8*split,6,accent);box(w*(.1+.8*split),h*.66,w*.8*(1-split),6,'#ffd39b');
  }else if(id===3){
    const fraction=y/series.at(-1)[1];
    const count=26;
    for(let k=0;k<count;k++){
      const level=(k+1)/count;
      box(w*.19,h*(.85-.71*level),w*.62,h*.018,level<=fraction+1e-6?accent:muted);
    }
    halo(w*.84,h*(.85-.71*fraction));box(.1*w,h*(.85-.71*fraction),w*.06,3,ink);
    label(num(fraction*100,1)+'% I cuối',w/2,h*.95,16);
    line([[w*.13,h*.1755],[w*.87,h*.1755]],ink,2,true);
  }else if(id===4){
    const Y=v=>h*(.82-.66*v/1.8);
    [[x,.24,'Gate'],[y,.76,'Source']].forEach(([v,k,title])=>{
      line([[w*k,h*.14],[w*k,h*.83]],muted,10);
      dot(w*k,Y(v),mini?4:10,accent);label(title,w*k,h*.1);
      label(num(v)+' V',w*k,h*.94);
    });
    line([[w*.24,Y(x)],[w*.5,Y(x)],[w*.5,Y(y)],[w*.76,Y(y)]],accent,2,true);
    box(w*.4,Y(x),w*.2,Y(y)-Y(x),'#1682592a');halo(w*.24,Y(x));halo(w*.76,Y(y));
    label('Δ '+num(x-y)+' V',w*.5,h*.53,12);
  }else if(id===5){
    const Y=graph(0,1.8);
    const center=series[160][1];
    line([[X(.66),Y(center-.14*c.value)],[X(.94),Y(center+.14*c.value)]],'#ffbc81',3,true);
    line([[pad,Y(y)],[X(x),Y(y)],[X(x),h*.84]],ink,1,true);
    halo(X(.8),Y(center),'#ffbc81');
    label('Av '+num(c.value),w*.7,h*.26,16);
  }else if(id===6){
    const Y=graph(0,1.8);
    line([[pad,Y(.9)],[w-pad,Y(.9)]],ink,1,true);
    for(const t of [1.01,1.01+c.value/1000])line([[X(t),h*.12],[X(t),h*.84]],'#fa9a80',1);
    box(X(1.01),h*.12,X(1.01+c.value/1000)-X(1.01),h*.72,'#ffbd5466');
    line([[pad,Y(0)],[X(1),Y(0)],[X(1.02),Y(1.8)],[X(4.02),Y(1.8)],[X(4.04),Y(0)],[w-pad,Y(0)]],'#fff9',1.4,true);
    label(num(c.value,1)+' ps',w*.65,h*.33,18);
  }else if(id===7){
    line([[pad,h*.24],[X(1),h*.24],[X(1.02),h*.08],[X(4.02),h*.08],[X(4.04),h*.24],[w-pad,h*.24]],'#ffad80',2);
    const Y=graph(-820,820,.34,.84);
    line([[pad,Y(0)],[w-pad,Y(0)]],ink,1);
    const lead=h*(.24-.16*Math.max(0,Math.min(1,(x-1)/.02,(4.04-x)/.02)));
    line([[X(x),lead],[X(x),Y(y)]],'#ffad80',1,true);
    if(Math.abs(y)>1)dot(X(x),lead+(Y(y)-lead)*phase,mini?2:5,'#ffad80');
    halo(X(x),lead,'#ffad80');
  }else if(id===8){
    lab.cases.forEach((other,i)=>{
      const point=other.curve.reduce((best,p)=>Math.abs(p[0]-x)<Math.abs(best[0]-x)?p:best);
      const mid=w*(i+.5)/3,height=h*.61*point[1]/80;
      box(mid-w*.095,h*.18,w*.19,h*.61,muted);
      box(mid-w*.095,h*.18,w*.19,height,i===caseIndex?accent:'#7699c5');
      if(i===caseIndex)halo(mid,h*.18+height,'#103e8f');
      line([[mid-w*.095,h*.18+height],[mid+w*.095,h*.18+height]],ink,2);
      label(num(point[1],1)+' mV',mid,h*.12);label(num(other.x)+' nF',mid,h*.91);
    });
  }else{
    const Y=graph(-100,100);
    line([[pad,Y(0)],[w-pad,Y(0)]],ink,1.2);
    for(let k=0;k<series.length;k+=3){
      const [t,v]=series[k]; if(Math.abs(v)>1)box(X(t),Y(0),Math.max(1,w*.002),Y(v)-Y(0),v<0?'#8dd9ff44':'#ff744b44');
    }
    label('+',w*.11,h*.23,24);label('−',w*.11,h*.76,24);
    label(num(y,1)+' mV',w*.72,h*.3,18,y<0?'#8dd9ff':accent);
  }
}
function draw(){
  const [x,y]=rows()[sample];
  $('#range').value=sample;
  $('#reading').textContent=current.axis.split(' (')[0]+' = '+num(x,4)+' · '+current.signal+' = '+num(y,4);
  paint($('#scope'),current,variant,sample);
}
function catalog(){
  $('#catalog').innerHTML=names.map((name,k)=>'<section><h2>'+name+'</h2>'+labs.slice(k*2,k*2+2).map(lab=>'<button data-code="'+String(lab.id+1).padStart(2,'0')+'" data-open="'+lab.id+'" data-design="'+lab.id+'"><canvas aria-hidden="true"></canvas><span>'+lab.title+' ↗</span></button>').join('')+'</section>').join('');
}
function thumbnails(){
  document.querySelectorAll('#catalog canvas').forEach((canvas,i)=>{
    const lab=labs[i],curve=lab.cases[1].curve;
    paint(canvas,lab,1,Math.floor(curve.length*(i===8?.28:.57)),true);
  });
}
$('#play').onclick=start;
$('#range').oninput=e=>{stop();sample=+e.target.value;draw();};
$('#scope').onclick=e=>{
  stop();
  if(current.id!==8)return;
  const f=Math.max(0,Math.min(1,(e.offsetX-24)/(e.currentTarget.clientWidth-48)));
  if(current.id===8){selectCase(Math.min(2,Math.floor(e.offsetX*3/e.currentTarget.clientWidth)));return;}
  sample=nearest(rows()[0][0]+f*(rows().at(-1)[0]-rows()[0][0]));draw();
};
document.addEventListener('click',e=>{
  const key=e.target.closest('button')?.dataset;
  if(!key)return;
  if(key.open!==undefined){openLab(+key.open);if(!current)thumbnails();window.scrollTo(0,0);(current?$('#title'):$('#home h1')).focus();}
  if(key.case!==undefined){selectCase(+key.case);$('#options').children[variant].focus({preventScroll:true});}
  if(key.jump!==undefined){stop();sample=nearest(markers()[+key.jump]);draw();}
  if(key.source!==undefined){
    const a=document.createElement('a');
    a.href=URL.createObjectURL(new Blob([item().deck],{type:'text/plain'}));
    a.download=current.slug+'-'+(variant+1)+'.cir';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1500);
  }
});
window.addEventListener('resize',()=>current?draw():thumbnails());
const reduce=matchMedia('(prefers-reduced-motion: reduce)');
let alive=!reduce.matches,lastTick=0,clock=0;
const toggle=document.createElement('button');
toggle.id='motion';
document.body.prepend(toggle);
function updateMotion(){
 toggle.textContent=alive?'Ⅱ  Dừng hiệu ứng':'▷  Bật hiệu ứng';
 toggle.setAttribute('aria-pressed',String(alive));
 document.body.classList.toggle('paused',!alive);
}
toggle.onclick=()=>{alive=!alive;updateMotion();if(!alive)stop()};
reduce.onchange=()=>{alive=!reduce.matches;updateMotion()};
updateMotion();
const hints=['Kéo lên xuống để thay đổi Vout','Chạm vào vùng bên trái để tìm điểm gối','Kéo ngang qua tâm để chuyển dòng giữa hai nhánh','Vuốt lên để tăng điện áp đồng pha','Kéo chấm Gate theo chiều dọc','Kéo dọc đường cong để tìm vùng đảo pha','Kéo ngang để xem từng thời điểm','Chọn đỉnh dương hoặc âm để soi xung','Chạm từng cột để đổi tụ','Kéo qua hai cạnh để so sánh cực tính'];
const tip=document.createElement('div');
tip.id='hint';$('#scope').after(tip);
let held=false;
const screenCanvas=$('#scope');
function scrub(e){
 if(!current||current.id===8)return;
 const r=screenCanvas.getBoundingClientRect(),id=current.id;
 const t=[0,3,4].includes(id)?(.83-(e.clientY-r.top)/r.height)/.66:(e.clientX-r.left-24)/(r.width-48);
 stop();sample=nearest(rows()[0][0]+Math.max(0,Math.min(1,t))*(rows().at(-1)[0]-rows()[0][0]));draw();
}
screenCanvas.onpointerdown=e=>{held=true;screenCanvas.setPointerCapture(e.pointerId);scrub(e)};
screenCanvas.onpointermove=e=>{if(held)scrub(e)};
screenCanvas.onlostpointercapture=()=>held=false;
function animate(t){
 requestAnimationFrame(animate);
 if(!alive||document.hidden||t-lastTick<50)return;
 clock+=Math.min(t-lastTick,85)/1000;lastTick=t;
 if(current){if(!timer)paint(screenCanvas,current,variant,sample);return}
 document.querySelectorAll('#catalog canvas').forEach((canvas,i)=>{
 const lab=labs[i],curve=lab.cases[1].curve;
 const f=(1-Math.cos(clock*(.82+i*.04)+i))/2;
 paint(canvas,lab,1,Math.floor((curve.length-1)*f),true);
 });
}
requestAnimationFrame(animate);
if(labs.length===1)openLab(0);
else{catalog();openLab(-1);thumbnails();}
