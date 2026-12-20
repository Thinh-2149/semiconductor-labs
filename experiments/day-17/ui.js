const notes=['Nền giả lập 80, 160 và 240 mã cộng nhiễu nhỏ. 1 V tương ứng 1.800 mã.','1 mW tương ứng 400 mã. Cờ kỷ lục sáng khi công suất vượt đỉnh trước đó.','Ngưỡng lấy tại 65 °C. Nhịp 14 và 15 mô phỏng nhiễu nóng ngắn.','1 mV tương ứng 50 mã. Mỗi tỉ số dòng dùng cặp điểm chuẩn riêng.','Mốc giữa 2048, mỗi mV tương ứng 800 mã. Chốt lại ở nhịp 0, 32 và 72.','Mỗi mV tương ứng 40 mã. Dải chết quanh điểm giữa giúp hạn chế đếm sai.','1 mV tương ứng 40 mã. Lấy mẫu gần nhất mỗi 0,05 ms.','Lấy mẫu gần nhất mỗi 0,1 µs. Giá trị thời gian hiển thị theo nhịp lấy mẫu.','3,3 V ứng với mã 4095. Các xung thử ở nhịp 20, 51 và 79.','1 mã ứng với 40 µV. Dùng điện trở mỗi dây đã biết, dòng kích 1 mA.'];
const hints=['Kéo màn ảnh để dò cường độ','Chạm sườn đồi để tìm đỉnh','Chạm từng đèn để xem ba nhịp nóng','Xoay kim theo cung từ −20 đến 100 °C','Chạm một trong ba vùng để đến mốc TARE','Chạm nửa trái hoặc phải để chọn cực','Kéo dọc đường bao để xem đỉnh suy giảm','Chạm đồng hồ để chạy đến khi chốt','Chạm một trong ba xung cần lọc','Chạm đồng hồ bên trái hoặc phải để đổi dây'];
const actions=['Mẫu tối','Đến đỉnh','Xung giả','Mốc 25 °C','TARE tiếp','Lần đảo sau','Đỉnh xung','Nhịp chốt','Xung sau','Đổi dây'];
const keys=['Điện trở hồi tiếp','Dòng quang','Dòng phân cực','Tỉ số dòng','Hệ số gauge','Dòng kích','Điện trở xả','Điện dung','Hằng số B','Điện trở mỗi dây'];
let lab,q,k=0,t=0,playing=false,last=0,base,started,end=95;
const media=matchMedia('(prefers-reduced-motion: reduce)');
let motion=!media.matches;
function fx(){ $('#fx').textContent=motion?'Ⅱ Hiệu ứng':'▶ Hiệu ứng';$('#fx').setAttribute('aria-pressed',motion) }
fx();$('#fx').onclick=()=>{motion=!motion;stop();fx()};media.onchange=()=>{motion=!media.matches;stop();fx()};
function paint(){
 if(lab){$('#scene').innerHTML=draw(lab,q,k,t);return}
 document.querySelectorAll('#gallery span').forEach((el,i)=>{let l=labs[i];el.innerHTML=draw(l,l.cases[1],Math.floor((t*10+[63,69,80,38,50,56,18,24,52,62][i])%96),t)})
}
function show(){
 const row=q.rows[k];$('#range').value=k;$('#ticks').textContent='CLK '+String(k).padStart(2,'0')+' / 95';
 $('#numbers').innerHTML=['ADC · 12 bit',...lab.labels].map((label,i)=>'<div>'+label+'<strong>'+row[[0,5,6,7][i]]+'</strong></div>').join('');
 paint()
}
function stop(){playing=false;$('#play').textContent='▶ Phát'}
function seek(n){stop();k=Math.min(95,Math.max(0,Math.round(n)));show()}
function choose(n){
 q=lab.cases[n];[...$('#cases').children].forEach((el,j)=>el.setAttribute('aria-pressed',j===n));
 seek([60,78,78,36,51,63,15,38,51,49][lab.i])
}
function openLab(l){
 stop();lab=l;$('#home').hidden=!!l;$('article').hidden=!l;$('#back').style.visibility=l&&labs.length>1?'visible':'hidden';
 document.body.className=l?'d'+l.i:'';document.body.style.cssText=l?theme(l.i):'';
 window.scrollTo(0,0);if(!l){paint();return}
 let i=l.i;
 $('#title').textContent=l.name;$('#desc').textContent=l.note;$('#group').textContent=String(i+1).padStart(2,'0')+'　/　'+l.group.toUpperCase();
 $('#hint').textContent=hints[i];$('#model').textContent=notes[i]+' Dữ liệu đầu vào được lượng tử hóa từ Sensor Atlas, ngày 16.';
 $('#input').textContent=keys[i];$('#cases').innerHTML=l.cases.map((v,j)=>'<button data-case="'+j+'">'+v.title+'</button>').join('');
 $('#pair').innerHTML=labs.length===1?'<a href="../'+l.partner+'/demo.html">Bài cùng cặp ↗</a>':'<button data-open="'+(i^1)+'">'+labs[i^1].name+' ↗</button>';
 $('#jump').textContent=actions[i];$('pre').textContent=l.source;$('details').open=false;choose(1)
}
function play(until=95){if(playing){stop();return}if(k>=until)k=0;base=k;end=until;started=performance.now();playing=true;$('#play').textContent='Ⅱ Dừng';show()}
function jump(){
 const rows=q.rows;let n=0;
 switch(lab.i){
 case 1:n=rows.at(-1)[6];break;
 case 2:n=15;break;
 case 3:n=rows.findIndex(p=>p[5]>=25);break;
 case 4:case 5:case 8:{const ns=lab.i===8?[20,51,79]:rows.map((p,j)=>p[7]?j:-1).filter(j=>j>=0);n=ns.find(j=>j>k)??ns[0];break}
 case 6:n=rows.findIndex(p=>p[0]===Math.max(...rows.map(z=>z[0])));break;
 case 7:n=rows.findIndex(p=>p[7]);break;
 case 9:{let old=k;choose((lab.cases.indexOf(q)+1)%3);seek(old);return}
 }
 seek(n)
}
$('#jump').onclick=jump;$('#back').onclick=()=>openLab(null);$('#play').onclick=()=>play();$('#prev').onclick=()=>seek(k-1);$('#next').onclick=()=>seek(k+1);$('#range').oninput=e=>seek(+e.target.value);
$('#save').onclick=()=>{const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([lab.source],{type:'text/plain'}));a.download=lab.slug+'.sv';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1500)};
document.addEventListener('click',e=>{let d=e.target.closest('button')?.dataset;if(d?.open!==undefined)openLab(labs[+d.open]);if(d?.case!==undefined)choose(+d.case)});
const panel=$('#scene');
function tap(e){
 const r=panel.getBoundingClientRect(),x=(e.clientX-r.left)/r.width,y=(e.clientY-r.top)/r.height,third=Math.min(2,Math.max(0,Math.floor(x*3)));
 if(e.type==='pointermove'&&![0,1,3,6].includes(lab.i))return;
 switch(lab.i){
 case 2:seek(q.rows.findIndex(p=>p[7])-2+third);break;
 case 3:seek((Math.PI+Math.atan2(Math.min(-.000001,y*292-220),x*480-240))*95/Math.PI);break;
 case 4:seek([0,32,72][third]);break;
 case 5:seek(x<.5?0:31);break;
 case 7:seek(0);play(q.rows.findIndex(p=>p[7]));break;
 case 8:seek([20,51,79][third]);break;
 case 9:{let old=k;choose((lab.cases.indexOf(q)+(x<.5?2:1))%3);seek(old);break}
 case 1:case 6:seek((x*480-30)/4.4);break;
 default:seek(x*95)
 }}
panel.onpointerdown=e=>{panel.setPointerCapture(e.pointerId);tap(e)};
panel.onpointermove=e=>{if(panel.hasPointerCapture(e.pointerId))tap(e)};
function frame(now){
 requestAnimationFrame(frame);if(document.hidden||now-last<48)return;
 if(motion)t+=Math.min(80,now-last)/1000;last=now;
 if(playing){k=Math.min(end,base+Math.floor((now-started)/95));show();if(k===end)stop()}else if(motion)paint()
}
if(labs.length>1)$('#gallery').innerHTML=labs.map(l=>'<button data-open="'+l.i+'" style="'+theme(l.i)+'"><small>'+String(l.i+1).padStart(2,'0')+'　'+l.group.toUpperCase()+'</small><span></span><b>'+l.name+' ↗</b></button>').join('');
openLab(labs.length===1?labs[0]:null);requestAnimationFrame(frame)
