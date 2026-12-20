const $=q=>document.querySelector(q),labs=JSON.parse($('#data').textContent);
const colors=['101c2a edf6ff 73efce','ffe6a2 341b15 9b330c','2f1717 ffecc9 ff9d6c','efe4ff 382451 6b349e','c8e6e0 0a393d 076161','191631 ffeeff d3aaff','0b2420 f5fff7 9bf390','d6e9fa 0d334e 1746a3','f7d2b9 491d25 931f3e','403730 fbf4dc f8d573'].map(r=>r.split(' ').map(c=>'#'+c))
const theme=i=>'--bg:'+colors[i][0]+';--ink:'+colors[i][1]+';--a:'+colors[i][2]
const rep=(n,f)=>Array.from({length:n},(_,k)=>f(k)).join('')
const R=(x,y,w,h,c,r=0)=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="'+r+'" fill="'+c+'"/>'
const C=(x,y,r,c)=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+c+'"/>'
const T=(x,y,v,c,z=17)=>'<text x="'+x+'" y="'+y+'" text-anchor="middle" fill="'+c+'" font-family="Segoe UI, sans-serif" font-size="'+z+'" font-weight="600">'+v+'</text>'
const P=(d,c,w=2)=>'<path d="'+d+'" fill="none" stroke="'+c+'" stroke-width="'+w+'" stroke-linejoin="round" stroke-linecap="round"/>'
const ring=(x,y,r,c,w=2)=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" stroke="'+c+'" stroke-width="'+w+'" fill="none"/>'
function draw(l,q,n,t){
const i=l.i,[bg,b,a]=colors[i],r=q.rows,[x,A,B,m,reset,y,u,f]=r[n],phase=t%1;
const X=k=>30+k*4.4, path=(col,Y,lim=95,from=0)=>'M'+r.slice(from,lim+1).map((p,k)=>X(k+from)+' '+Y(p[col])).join('L');
let s=''
if(i===0){
 s=rep(2,k=>{
 const v=k?y:x,xx=25+k*240;
 return R(xx,38,185,196,'#040910',14)+rep(110,j=>C(xx+12+j*73%161,50+j*53%169,1.3+(j%3)*.72,j*31%3600<v?a:'#233542'))+T(xx+92,262,(k?'OUT  ':'IN  ')+v,b,21)
 })+P('M220 136h34m-10-10l10 10-10 10',b,3)+C(220+phase*34,136,4,a)+T(240,20,'− '+A+' LSB',a)
}else if(i===1){
 let Y=v=>240-v/20;
 s=C(345,80,43,'#fff8c1')+'<path d="'+path(0,Y)+' L448 241H30Z" fill="#bc562a"/>'+P(path(0,Y,n),b,4)+P('M'+X(u)+' '+Y(y)+'v-42h32l-10 9 10 9H'+X(u),b,3)+C(X(n),Y(x),9,a)+ring(X(n),Y(x),10+phase*8,'#fff2aa',3)+T(240,272,'Pmax = '+(y/400).toFixed(3)+' mW',b,21)
}else if(i===2){
 s=rep(3,k=>{let h=k<u;return R(50+132*k,64,115,149,'#190e10',16)+C(107+k*132,136,43,h?a:'#483236')+ring(107+k*132,136,49,h?'#ffe1af':'#6a4945')+T(107+k*132,143,k+1,h?bg:b,23)})+T(240,38,y?'CẢNH BÁO':'ĐANG THEO DÕI',a,21)+T(240,260,x+' / '+A+' LSB',b,18);
 if(f)s+=ring(371,136,52+phase*18,a)
}else if(i===3){
 let arc=v=>[240+172*Math.cos(Math.PI*(1+v)),220+172*Math.sin(Math.PI*(1+v))]
 s=rep(61,k=>{let [xx,yy]=arc(k/60);return C(xx,yy,k%5?2:5,k*2<=y+20?a:'#beabd3')})+P('M240 220L'+arc((y+20)/120).join(' '),a,7)+C(240,220,16,b)+T(75,246,'−20',b)+T(405,246,'100',b)+T(240,275,y+' °C',a,30)+T(240,26,'ΔVBE / '+u,b)
}else if(i===4){
 const Y=k=>235-k/21;
 s=rep(11,k=>P('M30 '+(35+20*k)+'H450',b+'33'))+P(path(0,Y),b,3)+P(path(6,Y,n),a,6)+C(X(n),Y(x),8,b)+P('M'+X(n)+' '+Y(x)+'V'+Y(u),a,3)+rep(3,k=>T(X([0,32,72][k])+12,25,'T'+(k+1),a))+T(240,267,'IN − TARE = '+y,b,22)
}else if(i===5){
 s=rep(6,k=>ring(240,140,40+k*16,b+'22'))+rep(2,k=>{let xx=k?388:92;return R(xx-49,85,98,110,u===(k?1:-1)?a:'#50436d',24)+T(xx,152,k?'+':'−',bg,42)})+P('M150 140H330',b,2)+C(240+(x-2048)/21,140,10,b)+C(240,140,40,bg)+T(240,150,y,a,30)+T(240,275,'Đảo cực · '+(u>0?'+':u<0?'−':'0'),b,18)
 if(f)s+=ring(240,140,45+phase*60,a,3)
}else if(i===6){
 let Y=v=>243-v*.051;
 s=rep(48,k=>R(X(k*2),Y(r[k*2][0]),4,r[k*2][0]*.051,'#337865'))+P(path(5,Y),a+'45',3)+P(path(5,Y,n),a,5)+C(X(n),Y(y),7,b)+P('M'+X(n)+' 24V245',b,1)+T(326,48,'PEAK  '+y,a,23)+T(240,275,'−35 LSB / CLK',b)
}else if(i===7){
 let k=r.findIndex(v=>v[7]),v=u?y:n;
 s=rep(48,j=>{let ang=Math.PI*2*j/48;return C(149+102*Math.sin(ang),139-102*Math.cos(ang),j%6?3:6,j<=v?a:b+'44')})+P('M149 139l'+(90*Math.sin(v*Math.PI/24))+' '+(-90*Math.cos(v*Math.PI/24)),a,5)+C(149,139,12,b)+T(149,277,(v/10).toFixed(1)+' µs',b,23)+R(325,28,80,219,'#afcce7',14)+R(325,247-x/4095*219,80,x/4095*219,a,10)+P('M290 137.5H438',b,3)+T(362,272,u?'ĐÃ CHỐT':'ĐANG ĐẾM',b,17)+T(368,19,'50%',a)
}else if(i===8){
 let Y=v=>226-v*.044;
 s=P(path(0,Y),b+'66',2)+P(path(5,Y,n,Math.min(2,n)),a,4)+rep(3,k=>{let j=[20,51,79][k];return ring(X(j),Y(r[j][0]),10,b,2)})+C(X(n),Y(y),7,b)+T(240,30,r.slice(Math.max(0,n-2),n+1).map(p=>p[0]).join('    ·    '),b,21)+T(240,269,f?'MEDIAN  '+y:'ĐỢI 3 MẪU',a,20)
}else{
 s=rep(2,k=>{let temp=k?y:u,X0=37+k*222;return R(X0,39,181,169,'#231f1b',12)+T(X0+90,76,k?'SAU BÙ':'HAI DÂY',b)+T(X0+90,146,temp+'°',k?a:'#ff9770',47)+R(X0+16,176,148*temp/120,9,k?a:'#ff9770',4)})+T(240,257,'− '+A+' µV',a,23)+P('M198 218H282',a,2)+C(198+84*phase,218,5,b)
}
return '<svg viewBox="0 0 480 292" aria-hidden="true">'+s+'</svg>'
}
