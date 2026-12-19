const $=s=>document.querySelector(s), labs=JSON.parse($('#data').textContent).map(i=>window.sensorAtlas[i]);
const palette=['101b39 a4f7ff f6cc62','ffe3aa 392215 80320a','d5eef0 133e54 005f73','2e154a fde3fa ffafdf','e2e8ef 183446 0e5684','121d32 e4f3ff 70ead4','38172c fff2dc ff9473','d1f6e3 113c39 065b4b','22261b f6efda edd36b','e8dfd1 302d25 993820'].map(a=>a.split(' ').map(x=>'#'+x));
const groups=['ÁNH SÁNG','TIẾP GIÁP','ĐO VI SAI','TIẾP XÚC','ĐO NHIỆT'];
const tips=['Rê ngang để đóng hoặc mở màn sáng','Kéo ngang để tìm đỉnh công suất','Kéo lên dọc nhiệt kế để làm nóng','Kéo ngang để thay đổi nhiệt độ hai BJT','Kéo thanh dầm sang trái hoặc phải','Rê ngang để đảo từ trường','Chạm trống để phát lại xung','Chạm điện cực để thay đổi điện dung','Kéo dọc để thay đổi nhiệt độ','Chạm vào dây để thay chiều dài tương đương'];
const acts=['Che sáng','Tìm cực đại','Làm lạnh','Về 25 °C','Bỏ tải','Đảo cực','Gõ lại','Đổi tụ','Về 25 °C','Đổi dây'];
const num=(v,n=3)=>Number(v.toFixed(n)).toLocaleString('vi-VN',{maximumFractionDigits:n});
const theme=i=>{let [bg,ink,a]=palette[i];return '--bg:'+bg+';--ink:'+ink+';--a:'+a};
const svg=(s,box='0 0 480 292')=>'<svg viewBox="'+box+'" aria-hidden="true">'+s+'</svg>';
const rep=(n,f)=>Array.from({length:n},(_,i)=>f(i)).join('');
const circle=(x,y,r,c,o=1)=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+c+'" opacity="'+o+'"/>';
const rect=(x,y,w,h,c,r=0)=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="'+r+'" fill="'+c+'"/>';
const line=(d,c,w=2)=>'<path d="'+d+'" fill="none" stroke="'+c+'" stroke-width="'+w+'" stroke-linecap="round" stroke-linejoin="round"/>';
const txt=(x,y,v,c,z=16)=>'<text x="'+x+'" y="'+y+'" text-anchor="middle" font-size="'+z+'" font-weight="600" font-family="Segoe UI,sans-serif" fill="'+c+'">'+v+'</text>';
const ring=(x,y,r,c,w=2)=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="none" stroke="'+c+'" stroke-width="'+w+'"/>';
function scene(l,c,j,t){
 const i=l.id,[x,y]=c.p[j],[bg,b,a]=palette[i],f=j/(c.p.length-1),u=t%1;
 let s='',z;
 if(i===0){
  s=rep(35,k=>circle(k*73%475,k*43%276+8,1.2,b,.25))+circle(73,136,48,a,.17)+circle(73,136,30,a)+rep(7,k=>circle(115+((t*.75+k/7)%1)*124,100+k*12,2+2*f,a,.1+.9*f))+rect(174,55,12,85-70*f,b,4)+rect(174,134+70*f,12,85-70*f,b,4)+rect(240,86,28,100,b,6)+line('M268 136H312V62H430V136H447 M312 136H335L335 96L401 136L335 176V136 M401 136H432',b,3)+rect(345,53,54,18,a,4)+txt(370,39,c.k+' kΩ',a)+txt(376,211,num(y)+' V',b,24)+txt(112,255,num(x)+' µA',a,20);
 }else if(i===1){
  s=circle(324,93,70,'#fff8bb',.36)+circle(324,93,47,'#fff8bb')+rep(10,k=>line('M'+(50+k*39)+' '+(25+((u+k/10)%1)*100)+'l-8 18','#fff6c788',3))+line('M164 198V248H104M164 248H242',b,9)+'<g transform="translate(84 104) skewX(-23)">'+rect(0,0,232,102,b,4)+rep(18,k=>rect(4+k%6*38,4+Math.floor(k/6)*32,34,29,'#246085',2))+'</g>'+rect(351,123,73,129,b,12)+rect(358,239-108*y/c.v,59,108*y/c.v,'#b5ef8e',5)+txt(382,278,num(y)+' mW',b,19)+txt(169,285,'V = '+num(x),b);
 }else if(i===2){
  s=rect(80,28,49,193,'#fff',25)+circle(104,229,39,'#fff')+circle(104,229,29,'#dd5333')+rect(93,211-169*f,22,175*f+22,'#dd5333',11)+rep(13,k=>line('M136 '+(211-k*14)+'h'+(k%3?9:21),b))+rep(6,k=>rect(213,70+k*21,191,16,k<3?'#7cb9c8':'#de916e',2))+rep(14,k=>circle(223+(k*37+t*26)%173,131+Math.sin(t*4+k)*f*30,3,b))+txt(309,46,num(x)+' °C',a,24)+txt(309,247,num(y,2)+' mV',b,26);
 }else if(i===3){
  s=rep(2,k=>{let X=145+190*k;return rect(X-66,73,132,138,k?'#873f99':'#562968',24)+line('M'+X+' 26V106m-30 0h60m-30 0v61m-24-20l24 20 24-20m-24 20v74',b,4)+rep(k?c.k:1,n=>circle(X,30+((t*.6+n/(k?c.k:1))%1)*196,5,a))+txt(X,265,k?10*c.k+' µA':'10 µA',b)})+txt(240,20,num(x)+' °C',a)+rect(177,117,126,46,bg,23)+txt(240,146,num(y,2)+' mV',a,19);
 }else if(i===4){
  z=x/1000*44;s=rep(2,k=>line('M'+(k?388:92)+' 165v65m-32 0h64',b,9))+line('M40 152 Q240 '+(152+2*z)+' 440 152',a,22)+rep(17,k=>{let q=(k+1)/18;return circle(40+400*q,152+4*q*(1-q)*2*z,3,bg)})+line('M240 54v'+(60+z)+'m-10-10l10 10 10-10',b,4)+txt(240,38,num(x)+' µε',b,23)+txt(240,264,num(y)+' mV',a,24);
 }else if(i===5){
  s=rep(5,k=>ring(240,144,42+20*k,'#5fe4cd35'))+rep(36,k=>{let r=k*Math.PI/18;return line('M'+(240+111*Math.cos(r))+' '+(144+111*Math.sin(r))+'l'+9*Math.cos(r)+' '+9*Math.sin(r),b,1)})+'<g transform="rotate('+(x*.9)+' 240 144)"><path fill="#ff7966" d="M240 40l16 104h-32Z"/><path fill="'+a+'" d="M240 248l16-104h-32Z"/></g>'+circle(240,144,15,b)+circle(240,144,6,bg)+txt(53,139,'−B',a,24)+txt(429,139,'+B',a,24)+txt(240,288,num(y)+' mV',a,19);
 }else if(i===6){
  z=y/100;s=rep(4,k=>ring(240,146,50+((t*.7+k/4)%1)*88,'#ff9a7850',2+4*z))+circle(240,146,90,b)+circle(240,146,81,'#9e4653')+circle(240,146,46+24*z,a)+circle(240,146,34,bg)+txt(240,152,num(y,1),b)+line('M428 29L'+(299+z*12)+' '+(120-z*44),b,15)+circle(299+z*12,120-z*44,17,a)+txt(68,260,num(x,2)+' ms',b,18)+txt(394,260,'mV',a);
 }else if(i===7){
  s=rect(76,71,328,157,'#92cabb',36)+rep(8,k=>rect(98+36*k,94,19,108,k<y/3.3*8?a:'#ddfff3',9))+rep(4,k=>ring(240,126,28+14*k,b+'55',2))+rect(216,12,48,129,'#f7ae79',24)+rect(224,98,32,32,'#ffdbbc',14)+rect(77,244,326,9,'#8abdaa',5)+rect(77,244,326*y/3.3,9,a,5)+line('M240 235v25',b,2)+txt(240,284,num(y)+' V',b,20);
 }else if(i===8){
  s=rep(5,k=>{let w=30+((t*.24+k/5)%1)*100;return ring(240,131,w,'#ff9a4544',f*6+1)})+line('M211 166L144 263M268 166L335 263',b,7)+circle(240,129,71,'#e8bb5a')+circle(240,129,62,'hsl('+(190-186*f)+',69%,43%)')+circle(218,104,16,'#ffffff47')+txt(240,144,num(x,1)+'°','#fff',30)+txt(240,274,num(y)+' V',a,18);
 }else{
  s=rect(22,71,118,142,b,8)+rect(32,86,98,62,'#ceeca5',4)+txt(81,120,num((y-100)/.385,1)+'°',b,22)+circle(81,181,22,'#faf3df')+rep(2,k=>{let Y=101+k*88;return line('M140 '+Y+'h30'+rep(c.k*2,()=> 'q10 '+(k?44:-44)+' 20 0')+'H329',k?b:a,5)})+rect(328,71,122,151,'#bac2c3',28)+line('M329 101H420v16h-62v18h62v18h-62v18h62v18h-91',a,5)+txt(389,252,num(x)+' °C',b,20)+txt(106,252,'Đọc được',b);
 }
 return svg(s)
}

let lab,c,idx=0,clock=0,run=false,start=0,stamp=0;
const reduced=matchMedia('(prefers-reduced-motion: reduce)');
let motion=!reduced.matches;
function animateLabel(){$('#motion').textContent=motion?'Ⅱ Hiệu ứng':'▶ Hiệu ứng';$('#motion').setAttribute('aria-pressed',motion)}
$('#motion').onclick=()=>{motion=!motion;if(!motion)stop();animateLabel()};
reduced.onchange=()=>{motion=!reduced.matches;animateLabel()};
animateLabel();
function plot(){
 const pts=c.p,[x,y]=pts[idx],X=v=>14+452*(v-pts[0][0])/(pts.at(-1)[0]-pts[0][0]);
 const ys=lab.cases.flatMap(q=>q.p.map(v=>v[1])),lo=Math.min(...ys),hi=Math.max(...ys),Y=v=>113-97*(v-lo)/(hi-lo);
 const [,b,a]=palette[lab.id];
 const path=q=>'M'+q.p.map(([t,v])=>X(t).toFixed(2)+' '+Y(v).toFixed(2)).join('L');
 $('#curve').innerHTML=svg(rep(5,k=>line('M14 '+(16+24.25*k)+'H466',b+'28',1))+lab.cases.filter(q=>q!==c).map(q=>line(path(q),b+'55',1.5)).join('')+line(path(c),a,3)+line('M'+X(x)+' 9V116',b,1)+circle(X(x),Y(y),6,a)+txt(53,136,num(pts[0][0])+' '+lab.xu,b,14)+txt(422,136,num(pts.at(-1)[0])+' '+lab.xu,b,14),'0 0 480 146');
 $('#read').innerHTML='<span>'+lab.axis+' '+num(x,4)+' '+lab.xu+'</span><span>'+lab.signal+' '+num(y,4)+' '+lab.yu+'</span>';
 $('#slider').value=idx;paint()
}
function paint(){
 if(lab){$('#scene').innerHTML=scene(lab,c,idx,clock);return}
 document.querySelectorAll('#atlas span').forEach((el,i)=>{const l=labs[i],q=l.cases[1],f=(1-Math.cos(clock*.85+i+1))/2;el.innerHTML=scene(l,q,Math.floor((q.p.length-1)*(i===6?f*.24:f)),clock)})
}
function stop(){run=false;$('#play').textContent='▶ Quét'}
function seek(j){stop();idx=Math.min(c.p.length-1,Math.max(0,Math.round(j)));plot()}
function choose(n){
 c=lab.cases[n];$('#slider').max=c.p.length-1;
 [...$('#cases').children].forEach((el,i)=>{el.classList.toggle('active',i===n);el.setAttribute('aria-pressed',i===n)});
 $('#score').textContent=num(c.v,4)+' '+(lab.id===7?lab.xu:lab.yu);
 $('pre').textContent=c.deck;
 seek(c.idx)
}
function openLab(l){
 stop();lab=l;$('#cover').hidden=!!l;$('article').hidden=!l;$('#home').style.visibility=l&&labs.length>1?'visible':'hidden';
 document.body.className=l?'d'+l.id:'';document.body.style.cssText=l?theme(l.id):'';
 if(!l){paint();window.scrollTo(0,0);return}
 $('#name').textContent=l.name;$('#note').textContent=l.note;$('#knob').textContent=l.knob;$('#label').textContent=l.label;$('#hint').textContent=tips[l.id];
 $('#group').textContent=String(l.id+1).padStart(2,'0')+' / '+groups[l.id>>1];
 $('#cases').innerHTML=l.cases.map((q,n)=>'<button data-n="'+n+'">'+num(q.k)+' '+l.unit+'</button>').join('');
 $('#pair').innerHTML=labs.length===1?'<a href="../'+l.partner+'/index.html">Bài cùng cặp ↗</a>':'<button data-id="'+(l.id^1)+'">'+labs[l.id^1].name+' ↗</button>';
 $('#slider').setAttribute('aria-label',l.axis);$('#action').textContent=acts[l.id];choose(1);window.scrollTo(0,0)
}
function play(){if(run){stop();return}start=performance.now();run=true;idx=0;plot();$('#play').textContent='Ⅱ Dừng'}
$('#play').onclick=play;$('#prev').onclick=()=>seek(idx-1);$('#next').onclick=()=>seek(idx+1);$('#jump').onclick=()=>seek(c.idx);
$('#home').onclick=()=>openLab(null);$('#slider').oninput=e=>seek(+e.target.value);
$('#save').onclick=()=>{let a=document.createElement('a');a.download=lab.slug+'-'+(lab.cases.indexOf(c)+1)+'.cir';a.href=URL.createObjectURL(new Blob([c.deck],{type:'text/plain'}));a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1500)};
function special(){
 switch(lab.id){
 case 6:stop();play();break;
 case 7:case 9:choose((lab.cases.indexOf(c)+1)%3);break;
 case 5:seek(c.p.length-1-idx);break;
 case 3:case 8:seek(c.p.findIndex(v=>v[0]===25));break;
 case 4:seek((c.p.length-1)/2);break;
 case 1:seek(c.idx);break;
 default:seek(0)
 }}
$('#action').onclick=special;
document.addEventListener('click',e=>{const k=e.target.closest('button')?.dataset;if(k?.id!==undefined)openLab(labs[+k.id]);if(k?.n!==undefined)choose(+k.n)});
for(const el of [$('#curve'),$('#scene')]){
 function move(e){
 const r=el.getBoundingClientRect(),art=el.id==='scene';
 let f=(e.clientX-r.left)/r.width;
 if(art&&[6,7,9].includes(lab.id)){if(e.type==='pointerdown')special();return}
 if(art&&[2,8].includes(lab.id))f=1-(e.clientY-r.top)/r.height;
 if(!art)f=(f*480-14)/452;
 const target=c.p[0][0]+f*(c.p.at(-1)[0]-c.p[0][0]);
 seek(c.p.reduce((best,q,i)=>Math.abs(q[0]-target)<Math.abs(c.p[best][0]-target)?i:best,0))
 }
 el.onpointerdown=e=>{el.setPointerCapture(e.pointerId);move(e)};
 el.onpointermove=e=>{if(el.hasPointerCapture(e.pointerId))move(e)}
}
function tick(t){
 requestAnimationFrame(tick);if(document.hidden||t-stamp<50)return;
 if(motion)clock+=Math.min(85,t-stamp)/1000;stamp=t;
 if(run){
 const f=Math.min(1,(t-start)/5500),p=c.p,target=p[0][0]+(p.at(-1)[0]-p[0][0])*(lab.id===6?f*f:f);
 while(idx+1<p.length&&p[idx+1][0]<=target)idx++;
 if(f>=1){idx=p.length-1;stop()}plot()
 }else if(motion)paint()
}
if(labs.length>1)$('#atlas').innerHTML=labs.map(l=>'<button style="'+theme(l.id)+'" data-id="'+l.id+'"><small>'+String(l.id+1).padStart(2,'0')+'　'+groups[l.id>>1]+'</small><span></span><b>'+l.name+' ↗</b></button>').join('');
openLab(labs.length===1?labs[0]:null);requestAnimationFrame(tick)
