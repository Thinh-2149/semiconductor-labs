const names=digital?['Mức đặt','Điều khiển gate','Phân bố xung','Khởi động','Bảo vệ']:['Chỉnh lưu','Tụ điện','Ổn áp','Giới hạn dòng','Cuộn cảm'];
const hints=['Kéo ngang để theo dõi từng bán kỳ','Chạm trái hoặc phải để đổi bán kỳ','Chạm vào pin để phát lại quá trình xả','Chọn tụ trái hoặc phải để xem hai pha','Kéo ngang để tìm vùng ổn áp','Chạm transistor để thay đổi dòng tải','Rê kim theo vòng cung để dò đỉnh dòng','Kéo dọc để đổi mức kích','Chọn một vòng dây để xem từng đoạn dòng','Chạm lõi từ để ngắt khóa','Chạm bậc để dò ngưỡng','Kéo trên hai thanh để chọn thời điểm','Chạm gate H hoặc L để tìm lúc bật','Xoay quanh vòng để chọn pha','Chạm điểm để xem bit tại nhịp đó','Kéo ngang để dò chuỗi xung','Chạm khóa để đến lần nhả tiếp theo','Chạm đường nguồn cần bật','Chạm vành để chọn mức ngắt','Chạm dòng để tìm lần thử lại'];
const actions=['Cuối chu kỳ','Đỉnh kế','Bắt đầu xả','Đỉnh ra','Qua 5 V','Kích 10 V','Đỉnh dòng','Kích 5 V','Đỉnh dòng','Về 10%','Đạt đích','Đổi chiều','Khoảng chết','Pha kế','Xung kế','Vừa khóa','Nhả reset','Đủ nguồn','Ngắt','Thử lại'];
const scale=['','','','','','','','','','','Mức ra','Bám yêu cầu','Gate','Kênh bật','Tổng số xung','Chuỗi xung','Trạng thái','Đường đã bật','Ngưỡng bảo vệ','Cấp nguồn'];
let lab,c,k=0,t=0,run=false,start,base,last=0;
const reduce=matchMedia('(prefers-reduced-motion: reduce)');let motion=!reduce.matches;
function fx(){ $('#fx').textContent=motion?'Ⅱ Hiệu ứng':'▷ Hiệu ứng';$('#fx').setAttribute('aria-pressed',motion)}
fx();$('#fx').onclick=()=>{motion=!motion;stop();fx()};reduce.onchange=()=>{motion=!reduce.matches;stop();fx()};
function art(){
 if(lab){$('#stage').innerHTML=scene(lab,c,k,t);return}
 document.querySelectorAll('#menu span').forEach((el,j)=>{
 if(el.parentElement.hidden)return;
 let l=labs[j],q=l.cases[1],n=q.rows.length;
 let at=digital?(Math.floor(t*9)+[20,36,30,2,71,50,36,50,19,13][j])%96:Math.floor((q.idx+t*n*.105)%n);
 if(!digital&&l.i===6)at=Math.floor((q.idx+t*6)%(n*.3));
 el.innerHTML=scene(l,q,at,t)
 })
}
function stop(){run=false;$('#go').textContent='▶ Phát'}
function plot(){
 let r=c.rows,j=lab.i,[x,v,y,u,f]=r[k],[bg,b,a]=themes[j],data=r.map(p=>p[2]);
 const min=Math.min(0,...data),max=Math.max(1,...data),X=n=>4+472*(r[n][0]-r[0][0])/(r.at(-1)[0]-r[0][0]),Y=z=>58-50*(z-min)/(max-min);
 let d='M'+r.map((p,n)=>(digital&&n?X(n)+' '+Y(r[n-1][2])+'L':'')+X(n)+' '+Y(p[2])).join('L');
 $('#strip').innerHTML=svg(P('M4 58H476',b+'55',1)+P(d,a,2)+P('M'+X(k)+' 0V64',b,1.6)+C(X(k),Y(y),4,b),'0 0 480 64');
 $('#slider').value=k;
 $('#values').innerHTML=lab.labels.map((n,h)=>h===0&&[4,5,7].includes(j)?'':'<span>'+n+'　'+fmt(r[k][h],3)+'</span>').join('');
 let status;
 if(digital)status=[y+' / 180',f?'Đã bám':'Đang đổi',y?'H':u?'L':'OFF',y.toString(2).padStart(4,'0'),r.slice(0,k+1).reduce((s,p)=>s+p[2],0),u?'BURST':'SKIP',y?'RESET':'RUN',y.toString(2).padStart(3,'0'),f?'TRIP':'RUN',y?'ON':'OFF'][j-10];
 $('#summary').innerHTML=(digital?scale[j]:lab.metric)+'<strong>'+(digital?status:fmt(c.value,4)+' '+lab.scale)+'</strong>';art()
}
function seek(n){stop();k=Math.max(0,Math.min(c.rows.length-1,Math.round(n)));plot()}
function choose(n){
 c=lab.cases[n];$('#slider').max=c.rows.length-1;
 [...$('#presets').children].forEach((el,h)=>{el.classList.toggle('active',h===n);el.setAttribute('aria-pressed',h===n)});
 $('pre').textContent=digital?lab.source:c.source;seek(digital?[23,33,12,4,62,33,34,12,20,14][lab.i-10]:c.idx)
}
function openLab(l){
 stop();lab=l;$('#welcome').hidden=!!lab;$('article').hidden=!lab;
 $('#home').style.visibility=l&&labs.length>1?'visible':'hidden';
 document.body.className=(digital?'digital':'analog')+(l?' v'+l.i:'');document.body.style.cssText=l?theme(l.i):'';window.scrollTo(0,0);if(!l){art();return}
 let j=l.i%10;
 $('#series').textContent=String(j+1).padStart(2,'0')+' / '+names[j>>1].toUpperCase();
 $('#name').textContent=l.title;$('#note').textContent=l.note;$('#param').textContent=l.control;
 $('figcaption').textContent=hints[l.i];$('#mark').textContent=actions[l.i];
 $('#presets').innerHTML=l.cases.map((q,h)=>'<button data-case="'+h+'">'+fmt(q.k)+' '+(l.unit||'')+'</button>').join('');
 $('#pair').innerHTML=labs.length===1?'<a href="../'+l.partner+'/demo.html">Bài cùng cặp ↗</a>':'<button data-open="'+(j^1)+'">'+labs[j^1].title+' ↗</button>';
 $('details').open=false;choose(1)
}
function nextHit(test){const list=c.rows.map((p,n)=>test(p,n)?n:-1).filter(n=>n>=0);seek(list.find(n=>n>k)??list[0]??0)}
function near(x){seek(c.rows.reduce((best,p,j)=>Math.abs(p[0]-x)<Math.abs(c.rows[best][0]-x)?j:best,0))}
function jump(){
 switch(lab.i){
 case 0:near(12);break;
 case 1:nextHit((p,n)=>n&&n<c.rows.length-1&&p[2]>c.rows[n-1][2]&&p[2]>=c.rows[n+1][2]);break;
 case 2:near(.202);break;
 case 4:nextHit(p=>p[2]>=5);break;
 case 11:nextHit((p,n)=>n%24===0);break;
 case 13:seek((k+4)%96);break;
 case 10:case 12:case 17:case 18:nextHit((p,n)=>p[4]&&(!n||!c.rows[n-1][4]));break;
 default:if(digital)nextHit(p=>p[4]);else seek(c.idx)
 }}
function play(){if(run){stop();return}if(k===c.rows.length-1)k=0;start=performance.now();base=k;run=true;$('#go').textContent='Ⅱ Dừng';plot()}
$('#go').onclick=play;$('#minus').onclick=()=>seek(k-1);$('#plus').onclick=()=>seek(k+1);$('#mark').onclick=jump;$('#slider').oninput=e=>seek(+e.target.value);$('#home').onclick=()=>openLab(null);
$('#file').onclick=()=>{let a=document.createElement('a');a.download=lab.slug+(digital?'.sv':'-'+c.k+'.cir');a.href=URL.createObjectURL(new Blob([$('pre').textContent],{type:'text/plain'}));a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1500)};
function pointer(e){
 let box=e.currentTarget.getBoundingClientRect(),h=(e.clientX-box.left)/box.width,v=(e.clientY-box.top)/box.height,j=lab.i;
 let r=c.rows;
 if(e.currentTarget.id==='stage'){
 if(e.type==='pointermove'&&![0,4,6,7,8,10,11,13,14,15].includes(j))return;
 switch(j){
 case 1:case 3:near(h<.5?10.25:10.75);return;
 case 2:near(.202);play();return;
 case 5:choose((lab.cases.indexOf(c)+1)%3);return;
 case 6:{const level=250*(Math.PI+Math.atan2(Math.min(-.0001,v*284-219),h*480-235))/Math.PI;
 seek(r.slice(0,c.idx+1).reduce((m,p,n)=>Math.abs(p[2]-level)<Math.abs(r[m][2]-level)?n:m,0));return}
 case 7:h=1-v;break;
 case 9:near(100);play();return;
 case 10:seek(4+Math.ceil(Math.min(180,Math.max(1,h*180))/c.k)-1);return;
 case 12:nextHit(p=>p[h<.5?2:3]);return;
 case 13:seek(16*Math.floor(k/16)+(Math.round(8*Math.atan2(h*480-240,141-v*284)/Math.PI)+16)%16);return;
 case 14:seek(Math.max(0,Math.min(5,Math.round((v*284-37)/37)))*16+Math.max(0,Math.min(15,Math.round((h*480-43)/26))));return;
 case 16:case 19:jump();return;
 case 17:{let bit=1<<Math.min(2,Math.max(0,Math.round((v*284-59)/80)));nextHit((p,n)=>(p[2]&bit)&&(!n||!(r[n-1][2]&bit)));return}
 case 18:choose(Math.min(2,Math.max(0,Math.floor(h*3))));return
 }}
 near(r[0][0]+h*(r.at(-1)[0]-r[0][0]))
}
for(const el of [$('#stage'),$('#strip')]){
 el.onpointerdown=e=>{el.setPointerCapture(e.pointerId);pointer(e)};
 el.onpointermove=e=>{if(el.hasPointerCapture(e.pointerId))pointer(e)}
}
document.addEventListener('click',e=>{
 let d=e.target.closest('button')?.dataset;if(!d)return;
 if(d.open!==undefined)openLab(labs[+d.open]);
 if(d.case!==undefined)choose(+d.case);
 if(d.filter!==undefined){let h=+d.filter;$('#menu').classList.toggle('focus',h>=0);[...$('#menu').children].forEach((el,j)=>el.hidden=h>=0&&(j>>1)!==h);[...$('#filter').children].forEach((el,j)=>el.classList.toggle('active',j===h+1));art()}
});
function frame(now){
 requestAnimationFrame(frame);if(document.hidden||now-last<55)return;
 if(motion)t+=Math.min(now-last,100)/1000;last=now;
 if(run){let r=c.rows;k=Math.min(r.length-1,base+Math.floor((now-start)/(digital?100:27)));if(k===r.length-1)stop();plot()}
 else if(motion)art()
}
if(labs.length>1){
 $('#filter').innerHTML=['Tất cả',...names].map((v,j)=>'<button class="'+(j?'':'active')+'" data-filter="'+(j-1)+'">'+v+'</button>').join('');
 $('#menu').innerHTML=labs.map((l,j)=>'<button data-open="'+j+'" style="'+theme(l.i)+'"><small>'+String(j+1).padStart(2,'0')+' / '+names[j>>1]+'</small><span></span><b>'+l.title+' ↗</b></button>').join('')
}
openLab(labs.length===1?labs[0]:null);requestAnimationFrame(frame)
