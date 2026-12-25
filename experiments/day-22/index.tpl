<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Logic in Motion · CMOS 22</title>
<style>
*{box-sizing:border-box}body{background:var(--bg);color:var(--fg);margin:0;font:16px/1.4 Arial,sans-serif}main{max-width:1240px;margin:auto;padding:24px 4%}header,nav,.flex,footer,.keys,.read{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}header,footer,nav,small,.tag,.read{font:bold 13px/1.45 Consolas,monospace}header{padding-bottom:12px;border-bottom:1px solid}a,button{color:inherit;text-decoration:none;cursor:pointer}button,nav a{padding:9px 14px;border:1px solid;border-radius:8px;background:none;font:inherit}.active,button:hover,nav a:hover{background:var(--fg);color:var(--bg)}h1,h2,h3,p{margin:0}h1{font:normal clamp(54px,8vw,108px)/1 Georgia;letter-spacing:-.075em}em{color:var(--hot)}.hero{padding:32px 0}.hero p{max-width:29ch}#shelf{display:grid;grid-template-columns:repeat(5,1fr);gap:13px}article{min-width:0}article>a{display:block;border-radius:15px;padding:11px;margin-top:10px;transition:transform .2s}article>a:hover{transform:translateY(-5px)}article canvas{border-radius:8px}article h3{font-size:clamp(19px,2vw,28px);letter-spacing:-.05em}canvas{display:block;width:100%}article .tag{display:block;margin-top:10px}nav{margin:16px 0}footer{margin:22px 0;font-weight:400}.lab{display:grid;grid-template-columns:1.55fr 1fr;gap:18px 26px;grid-template-areas:'view intro' 'view keys' 'wave wave';align-items:center}.view{grid-area:view;min-width:0}.intro{grid-area:intro}.panel{grid-area:keys}.wave{grid-area:wave;min-width:0}.lab canvas{cursor:pointer;touch-action:pan-y}#stage{border-radius:22px}#scope{border-radius:8px;margin-top:10px}h2{font:bold clamp(42px,5vw,80px)/1 Arial;letter-spacing:-.068em;margin:7px 0}.eq{font:24px Georgia;margin:12px 0}.keys{justify-content:flex-start;gap:7px;margin:9px 0}.keys button{font-size:14px}#inputs button{font:bold 19px monospace}.read{border-block:1px solid;padding:10px 0}.read b{font-size:17px}.view small{display:block;text-align:center;margin-top:8px}input{width:100%;accent-color:var(--hot)}details{margin:14px 0}summary{cursor:pointer}table{border-collapse:collapse;width:100%;text-align:center;font:14px monospace}td,th{padding:6px;border-bottom:1px solid}td button{padding:4px 14px}.n1,.n5,.n8{grid-template-areas:'intro view' 'keys view' 'wave wave';grid-template-columns:1fr 1.55fr}.n1 h2,.n3 h2,.n7 h2{font-family:Georgia;font-weight:400;font-style:italic}.n1 #stage{border-radius:170px 170px 0 0}.n2,.n6{grid-template-columns:1fr 1fr;grid-template-areas:'intro keys' 'view wave'}.n2 #stage,.n6 #stage{border-radius:0}.n3,.n9{grid-template-areas:'intro view' 'keys view' 'wave view';grid-template-columns:1fr 1.25fr}.n3 #stage{border-radius:40% 40% 5% 5%}.n4 .intro,.n8 .intro{border-left:6px solid;padding-left:20px}.n5 h2,.n4 h2{font-family:monospace;text-transform:uppercase}.n5 #stage{border-radius:0 54px}.n7{grid-template-areas:'intro intro' 'view keys' 'view wave';grid-template-columns:1.1fr 1fr}.n7 .intro{display:flex;flex-wrap:wrap;gap:16px;align-items:center}.n7 .intro p{max-width:40ch}.n9 #stage{border-radius:50%}
@media(max-width:850px){main{padding:15px}#shelf{grid-template-columns:1fr 1fr}article:last-child{grid-column:span 2;display:grid;grid-template-columns:1fr 1fr;gap:8px}article:last-child>small{grid-column:span 2}.lab{display:flex;flex-direction:column;align-items:stretch;gap:10px}.lab .intro{display:block}nav a,.keys button{padding:8px;font-size:13px}nav{gap:4px}.hero{padding:18px 0}.eq{margin:5px 0}#inputs button{font-size:16px}.keys{gap:5px}.read{font-size:11px}.read b{font-size:14px}td,th{padding:4px;font-size:12px}article>a{padding:8px}.n9 #stage{border-radius:25%}}@media(prefers-reduced-motion:reduce){*{transition:none!important}}
</style>
<main><header><a href="#home">THỊNH / SILICON NOTES</a><span>22 • 25 DEC 2026</span></header><div id=app></div><footer><span>NGSPICE • 1.8 V • LEVEL 1</span><span>Illustrative logic scenes · simulated voltages · time in ps</span></footer></main>
<script>
const labs=DATAHERE,$=id=>document.getElementById(id),pal=['192b27 e2fac6 befc4e 29473d','ffe3ce 5a1940 b12554 f6bdaf','f8d351 291e24 a02c18 f8e7a7','292342 fbf3cf f6aa55 453b69','204077 ecf4ff 8beee5 122e5e','f4f1df 233431 b53c22 e2daba','481e38 ffe8e2 ff9ac6 311529','d7f4ee 103f50 07756e f4fffb','fff1ce 41234e 8b3585 edd3a7','111827 e8e8ff 91a6ff 202b48'].map(s=>s.split(' ').map(x=>'#'+x))
const tips=['Tap a stacked switch to open or close the discharge path.','Touch either arch. Both inputs must be low for a high output.','Try the C bypass or flip a switch on the A–B route.','Turn the inner lock C, then try either outer tooth.','Pick a square on the Gray-code map. Rows are AB, columns CD.','Select a rail terminal. Each bank needs at least one high input to pull down.','Drag across the four signal flags to seek a bit pair.','Choose a mirror tile. Matching inputs light the center.','Tap any voter to change the majority.','Select a planet to flip a bit. Odd counts light the sun.']
const notes=['Two series NMOS devices pull Y low only for 11.','Parallel NMOS branches share a pull-up stack.','C alone can discharge the output, independently of A and B.','C enables a path through A or B.','Two series pairs compete to pull the output low.','Two parallel banks sit in series. Try 0101.','Local inverters generate both complemented inputs.','A mismatch opens a discharge path.','Two low votes turn on a series pair of complemented gates.','Four three-device paths detect even parity.']
let timer,reduce=matchMedia('(prefers-reduced-motion: reduce)').matches
function theme([b,f,a]){document.body.style.cssText='--bg:'+b+';--fg:'+f+';--hot:'+a}
const many=(n,fn)=>Array.from({length:n},(_,j)=>fn(j)),tau=2*Math.PI,gray=['00','01','11','10']
function pen(canvas){
let g=canvas.getContext('2d')
return {box(x,y,w,h,c,r=0){g.fillStyle=c;g.beginPath();g.roundRect(x,y,w,h,r);g.fill()},dot(x,y,r,c,w=0){g.beginPath();g.arc(x,y,r,0,tau);if(w){g.strokeStyle=c;g.lineWidth=w;g.stroke()}else{g.fillStyle=c;g.fill()}},line(p,c,w=5){g.strokeStyle=c;g.lineWidth=w;g.lineJoin='round';g.beginPath();p.forEach(([x,y])=>g.lineTo(x,y));g.stroke()},txt(s,x,y,c,z=31){g.fillStyle=c;g.font='bold '+z+'px monospace';g.textAlign='center';g.fillText(s,x,y)}}
}
function paint(cv,i,row,t){
let {box,dot,line,txt}=pen(cv),[bg,f,a,p]=pal[i],b=[...row.bits].map(Number),v=row.trace[t]/1.8,light=v>.5?a:f+'45',q=row.bits
box(0,0,900,560,p)
function bit(k,x,y,r=49){dot(x,y,r,b[k]?a:bg);dot(x,y,r,f,3);txt('ABCD'[k]+b[k],x,y+11,b[k]?bg:f,32)}
function lamp(x,y){dot(x,y,46+12*v,light);txt('Y',x,y+10,v>.5?bg:f)}
switch(i){
case 0:
line([[450,58],[450,477]],f,12);many(2,k=>{let y=183+k*178;box(220,y-55,460,110,bg,21);box(b[k]?260:480,y-37,160,74,b[k]?a:p,16);txt('AB'[k]+'  '+b[k],b[k]?340:560,y+11,b[k]?bg:f,38);dot(450,y,13,b[k]?a:f)})
lamp(450,61);many(3,k=>box(378+k*19,478+k*16,144-38*k,7,f));box(96,465-350*v,25,350*v,a);txt('V',108,508,f);break
case 1:
many(2,k=>{let x=258+384*k;box(x-143,132,286,341,bg,[143,143,0,0]);box(x-104,170,208,302,p,[104,104,0,0]);box(x-104,172,208,b[k]?72:292,f,[100,100,0,0]);bit(k,x,337,57)});line([[60,473],[840,473]],f,9);lamp(450,99);break
case 2:
line([[85,278],[196,278],[196,126],[699,126],[699,278],[815,278]],b[0]*b[1]?a:f,14)
line([[196,278],[196,418],[699,418],[699,278]],b[2]?a:f,14)
bit(0,333,126,62);bit(1,567,126,62);bit(2,450,418,62);lamp(801,278);txt('AB',450,234,f);txt('OR',450,300,a,44);break
case 3:
many(12,k=>{let h=k*tau/12;dot(450+222*Math.cos(h),282+222*Math.sin(h),12,f)})
dot(450,282,195,f,8);dot(450,282,119,a,5);bit(0,264,282);bit(1,636,282);bit(2,450,282,68);line([[450,196],[450+70*Math.sin(v*2-1),128]],a,14);lamp(450,451);break
case 4:
gray.forEach((r,m)=>{txt(r,184,153+m*100,f);txt(r,293+m*124,70,f);gray.forEach((c,k)=>{let sel=q==r+c,col=r=='11'||c=='11'?bg:a;box(236+k*124,93+m*100,114,90,col,11);txt(col==a?'1':'0',293+k*124,151+m*100,col==a?bg:f,38);if(sel)dot(293+k*124,137+m*100,40,'#ff8063',8)})});txt('AB',99,310,f);txt('CD',800,66,f);lamp(800,302);break
case 5:
many(2,k=>{let x=72+k*370;many(2,r=>{let y=137+r*284;line([[x,279],[x+88,y],[x+204,y],[x+292,279]],b[2*k+r]?a:f+'65',13);bit(2*k+r,x+146,y,56)});line([[x+292,279],[x+370,279]],f,11)});lamp(811,279);txt('A + B',218,292,f);txt('C + D',588,292,f);break
case 6:
;['00','01','10','11'].forEach((s,k)=>{let x=128+k*214;line([[x-73,90],[x-73,456]],f,6);box(x-70,116,151,202,q==s?a:bg,5);txt(s,x+6,221,q==s?bg:f,55);txt(s[0]!=s[1]?'HIGH':'LOW',x+5,274,q==s?bg:f,25);if(q==s)dot(x,404,20+22*v,a)});break
case 7:
many(2,k=>{let x=k?659:241;box(x-152,66,304,428,bg,145);many(6,m=>dot(x,278,44+28*m,b[k]?a:f+'66',4));bit(k,x,278,61)});box(443,56,14,448,f);lamp(450,278);break
case 8:
many(3,k=>{let x=174+276*k;box(x-86,276,172,192,b[k]?a:bg,32);dot(x,207,59,b[k]?a:bg);txt('ABC'[k],x,219,b[k]?bg:f,42);txt(b[k]?'YES':'NO',x,372,b[k]?bg:f,39)});txt(b.reduce((x,y)=>x+y)+' / 3',450,86,f,46);lamp(723,78);break
case 9:
many(3,k=>{let r=100+k*69,h=[-2.6,-.72,1.48][k];dot(450,280,r,f+'70',2);bit(k,450+r*Math.cos(h),280+r*Math.sin(h),41)});dot(450,280,51+18*v,light);txt('Y',450,291,v>.5?bg:f,37);break
}}
function home(){
theme(['#faf6e9','#21221e','#b44024'])
$('app').innerHTML='<div class="hero flex"><h1>Logic <em>in motion</em></h1><p>Ten CMOS cells. Flip the inputs, change the load and measure when the output crosses 0.9 V.</p></div><div id=shelf></div>'
;['Basic gates','Compound','Four inputs','Equality','Decisions'].forEach((s,k)=>{
let col=document.createElement('article');col.innerHTML='<small>0'+(k+1)+' / '+s+'</small>'
for(let i of [k*2,k*2+1]){
let l=labs[i],card=document.createElement('a');card.className='tile';card.href='#'+(i+1);card.style='background:'+pal[i][0]+';color:'+pal[i][1]
card.innerHTML='<canvas width=900 height=560></canvas><span class=tag>'+l.name+' ↗</span><h3>'+l.title+'</h3>'
let rows=l.cases[1].rows;paint(card.firstChild,i,rows.find(r=>r.delay&&r.y),90);card.onpointerenter=()=>paint(card.firstChild,i,rows.find(r=>r.delay&&!r.y),90);card.onpointerleave=()=>paint(card.firstChild,i,rows.find(r=>r.delay&&r.y),90);col.append(card)}
$('shelf').append(col)})
}
function show(){
clearInterval(timer);let i=Number(location.hash.slice(1))-1,l=labs[i];if(!l)return home()
let [bg,f,a,p]=pal[i];theme(pal[i])
$('app').innerHTML='<nav><a href="#home">← Index</a><a id=pair href="#'+((i^1)+1)+'">Pair · '+labs[i^1].name+' ↗</a><a id=src>↓ .cir</a></nav><div class="lab n'+i+'"><div class=intro><small>'+l.name+' &nbsp; / &nbsp; '+l.cases[0].count+' MOSFETs</small><h2>'+l.title+'</h2><div class=eq>Y = '+l.eq+'</div><p>'+notes[i]+'</p></div><div class=view><canvas width=900 height=560 id=stage aria-label="Logic controls"></canvas><small>'+tips[i]+'</small></div><div class=panel><small>TARGET INPUT</small><div class=keys id=inputs>'+many(l.n,()=>'<button class=bit></button>').join('')+'</div><small>OUTPUT LOAD</small><div class=keys>'+l.cases.map(c=>'<button class=load>'+c.load+' fF</button>').join('')+'</div><div class=read><span>RECORDED<br><b id=transition></b></span><span>FINAL Y<br><b id=final></b></span><span>DELAY<br><b id=delay></b></span></div></div><div class=wave><div class=flex><small id=now></small><small id=voltage></small></div><canvas id=scope aria-label="Output voltage trace"></canvas><input id=time type=range min=0 max=280 aria-label="Trace sample"><div class=keys><button id=prev>−10 ps</button><button id=play></button><button id=next>+10 ps</button><button id=slow>Slowest</button><button id=edge>50% out</button></div></div></div><details><summary>Truth table · '+(1<<l.n)+' states &amp; test method</summary><p>Choose an input word to replay its recorded Gray-code transition. The left input word always comes from the simulation. The buttons choose the destination. Delay is the first output crossing of 0.9 V relative to the changing input crossing 0.9 V at 30 ps. Hold means no logical change. Orange or bright markers follow the trace at 10 ps intervals. The table reports the settled sample at 2700 ps.</p><table><thead><tr><th>From</th><th>To</th><th>Y</th><th>V</th><th>ps</th></tr></thead><tbody id=table></tbody></table></details>'
let k=1,j=0,t=0,playing=false,cv=$('stage'),sc=$('scope'),rows,row,bs=[...document.querySelectorAll('.bit')],ls=[...document.querySelectorAll('.load')]
function draw(){
paint(cv,i,row,t);let w=sc.width,h=sc.height,{line,txt,dot,box}=pen(sc),x=n=>28+(w-56)*n/280,y=v=>h-29-(h-58)*v/1.8
box(0,0,w,h,p);line([[28,h/2],[w-28,h/2]],f+'66',2)
line(row.trace.map((v,n)=>[x(n),y(v)]),a,5);line([[x(t),8],[x(t),h-8]],f,2);dot(x(t),y(row.trace[t]),8,f)
txt('0.9 V',82,h/2-10,f,20);txt('Y',w-30,20,f,18)
$('now').textContent=(t*10-100)+' ps';$('time').value=t;$('voltage').textContent='Y = '+row.trace[t].toFixed(4)+' V'}
function pause(){clearInterval(timer);playing=false;$('play').textContent='▶ Play'}
function start(){pause();playing=true;$('play').textContent='Ⅱ Pause';timer=setInterval(()=>{t=t>=280?0:t+1;draw()},26)}
function seek(n){pause();t=Math.max(0,Math.min(280,Math.round(n)));draw()}
function select(n){
j=n;row=rows[j];bs.forEach((b,m)=>{b.textContent='ABCD'[m]+' '+row.bits[m];b.classList.toggle('active',row.bits[m]=='1')})
$('transition').textContent=row.old+'→'+row.bits;$('final').textContent=row.y;$('delay').textContent=row.delay?row.delay+' ps':'Hold';$('edge').disabled=!row.delay
$('table').innerHTML=rows.map((r,q)=>'<tr class="'+(j==q?'active':'')+'"><td>'+r.old+'</td><td><button>'+r.bits+'</button></td><td>'+r.y+'</td><td>'+r.volts+'</td><td>'+(r.delay||'—')+'</td></tr>').join('')
document.querySelectorAll('td button').forEach((b,m)=>b.onclick=()=>select(m));seek(reduce?280:13);if(!reduce)start()}
function slow(){select(rows.reduce((m,r,n)=>r.delay>rows[m].delay?n:m,0))}
function load(m,initial=false){k=m;let c=l.cases[k];rows=c.rows;ls.forEach((b,q)=>b.classList.toggle('active',q==k));$('src').href='data:text/plain;charset=utf-8,'+encodeURIComponent(c.source);$('src').download=l.name+'-'+c.load+'f.cir';initial?slow():select(j)}
function flip(m){select(rows.findIndex(r=>r.bits==[...row.bits].map((v,q)=>q==m?1-v:v).join('')))}
bs.forEach((b,m)=>b.onclick=()=>flip(m));ls.forEach((b,m)=>b.onclick=()=>load(m))
$('play').onclick=()=>playing?pause():start();$('prev').onclick=()=>seek(t-1);$('next').onclick=()=>seek(t+1);$('time').oninput=e=>seek(+e.target.value);$('slow').onclick=slow;$('edge').onclick=()=>seek(13+row.delay/10)
function point(e){let r=cv.getBoundingClientRect(),x=900*(e.clientX-r.left)/r.width,y=560*(e.clientY-r.top)/r.height
if(i==4||i==6){let word=i==4?gray[Math.max(0,Math.min(3,Math.floor((y-93)/100)))]+gray[Math.max(0,Math.min(3,Math.floor((x-236)/124)))]:Math.min(3,Math.floor(x/225)).toString(2).padStart(2,'0');return select(rows.findIndex(r=>r.bits==word))}
let planets=[-2.6,-.72,1.48].map((h,m)=>Math.hypot(x-450-(100+m*69)*Math.cos(h),y-280-(100+m*69)*Math.sin(h)))
flip([+(y>270),+(x>450),y>278?2:+(x>450),Math.abs(x-450)<102?2:+(x>450),0,2*+(x>401)+ +(y>280),0,+(x>450),Math.floor(x/300),planets.indexOf(Math.min(...planets))][i])}
cv.onpointerdown=point;cv.onpointermove=e=>{if(e.buttons&&i==6)point(e)}
function scrub(e){let r=sc.getBoundingClientRect();seek(((e.clientX-r.left)*sc.width/r.width-28)*280/(sc.width-56))}
sc.onpointerdown=scrub;sc.onpointermove=e=>{if(e.buttons)scrub(e)}
function size(){sc.width=Math.max(570,Math.round(sc.clientWidth*1.45));sc.height=sc.width>950?200:236;if(row)draw()}
size();window.onresize=()=>{if(cv.isConnected)size()};load(1,true)}
window.onhashchange=show;show()
</script></html>
