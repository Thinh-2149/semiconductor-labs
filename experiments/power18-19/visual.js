const $=s=>document.querySelector(s),labs=JSON.parse($('#data').textContent),digital=labs[0].i>=10;
const themes=['183934 f8f0cf ffcd6b','132d39 dcfeff 70eddf','e8bc87 3e241d 782514','48294e f9f5de ffb0de','e1eced 243450 114581','27392e f5f2db d4ec77','f5d6cc 41213a 9d2240','38241c fff0db f6b061','e4e0ff 262149 5e42a8','283249 f4f2fa f99d77','252247 f7eefa e5adff','e4f1f5 173146 106385','202d24 e4fdea 7befa6','24193a fff2eb ffad76','e9b449 251b16 612c10','132c40 f4f3e9 64e2ff','ebdfcb 423122 903410','16393d ebffff 88f4cd','382024 fff7ea ffac89','25273b edf3ff adbefc'].map(s=>s.split(' ').map(x=>'#'+x));
const theme=i=>'--paper:'+themes[i][0]+';--ink:'+themes[i][1]+';--key:'+themes[i][2];
const rep=(n,fn)=>Array.from({length:n},(_,j)=>fn(j)).join('');
const C=(x,y,r,c)=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+c+'"/>';
const O=(x,y,r,c,w=2)=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="none" stroke="'+c+'" stroke-width="'+w+'"/>';
const R=(x,y,w,h,c,r=0)=>'<rect x="'+x+'" y="'+y+'" width="'+Math.max(0,w)+'" height="'+Math.max(0,h)+'" rx="'+r+'" fill="'+c+'"/>';
const P=(p,c,w=2)=>'<path d="'+p+'" stroke="'+c+'" fill="none" stroke-width="'+w+'" stroke-linejoin="round" stroke-linecap="round"/>';
const T=(x,y,v,c,z=17)=>'<text x="'+x+'" y="'+y+'" text-anchor="middle" font-family="Segoe UI,sans-serif" font-size="'+z+'" font-weight="600" fill="'+c+'">'+v+'</text>';
const svg=(s,box='0 0 480 284')=>'<svg aria-hidden="true" viewBox="'+box+'">'+s+'</svg>';
const fmt=(x,d=3)=>Number(x.toFixed(d)).toLocaleString('vi-VN',{maximumFractionDigits:d});
function scene(l,c,k,t){
 let i=l.i,[bg,b,a]=themes[i],r=c.rows,[x,v,y,u,f]=r[k],w=t%1,q=k/(r.length-1),s='';
 const pos=j=>30+420*(r[j][0]-r[0][0])/(r.at(-1)[0]-r[0][0]);
 const path=(col,Y,lim=r.length-1)=>'M'+r.slice(0,lim+1).map((p,j)=>pos(j).toFixed(2)+' '+Y(p[col]).toFixed(2)).join('L');
 const pulse=(x,y,col)=>C(x,y,6,col)+O(x,y,8+w*10,col+'88',2);
 const coil=(x,y,n,d)=>'M'+x+' '+y+rep(n,()=> 'q'+d/2+' -40 '+d+' 0');
 if(i===0){
 s=R(319,31,113,212,b+'33',15)+R(327,235-40*y,97,40*y,a,8)+T(374,269,fmt(y)+' V',b,19)+P('M34 138H280',b+'88')+P('M'+rep(160,j=>(34+j*1.53)+' '+(138-82*Math.sin(j*Math.PI/40))+' '),b,3)+C(34+(x%2)*122,138-16.4*v,7,a)+P('M278 138h35m-10-8 10 8-10 8',u>.1?a:b+'44',3)+(u>.1?C(278+34*w,138,5,a):'')+T(151,261,'AC   /   1 kHz',b)
 }else if(i===1){
 s=P('M240 25L408 142L240 260L72 142Z',b+'44',10)+P('M25 142H72M408 142H430M240 25H455V118M455 166V260H240M438 118h34M438 166h34',b,2);
 const pts=[[72,142],[240,25],[408,142],[240,260]];
 for(let j=0;j<4;j++){
 let [h,d]=pts[j],[m,n]=pts[(j+1)%4],on=(j%2===0)===(v>=0)&&Math.abs(u)>.1;
 s+=C(h,d,8,b)+C((h+m)/2,(d+n)/2,15,on?a:'#54707c');
 if(on)s+=C(h+(m-h)*(v>=0?w:1-w),d+(n-d)*(v>=0?w:1-w),6,a)
 }
 s+=T(240,139,fmt(y)+' V',a,26)+T(240,166,Math.abs(u)<.1?'Tụ xả':v>=0?'AC +':'AC −',b)
 }else if(i===2){
 s=R(71,44,340,192,b,34)+R(410,105,21,66,b,6)+rep(12,j=>R(82+26.6*j,59,21,162,j<Math.round(y/4*12)?'#ffd680':'#755341',6))+T(240,27,'HOLD  /  '+fmt(x)+' ms',b)+T(240,270,fmt(y)+' V',a,26)
 }else if(i===3){
 s=rep(2,j=>{let h=j?353:127,level=j?y/8:Math.max(0,u)/8;return R(h-64,55,128,177,b+'22',22)+R(h-56,222-level*145,112,level*145,j?a:'#e3b448',10)+T(h,260,j?fmt(y)+' V':'MID '+fmt(u,2)+' V',b)})+P('M127 49V25H353V49',b,4)+rep(5,j=>C(129+((w+j/5)%1)*220,25,4,a))
 }else if(i===4){
 const Y=n=>243-n*34;s=rep(7,j=>P('M30 '+Y(j)+'H450',b+'22'))+P(path(2,Y),a,5)+P('M30 '+Y(5.1)+'H450',b,1)+P('M'+pos(k)+' 243V'+Y(y),b,2)+pulse(pos(k),Y(y),a)+T(335,42,fmt(y)+' V',a,26)+T(240,273,'Vin  '+fmt(x)+' V',b)
 }else if(i===5){
 s=P('M62 60H241V103M241 183V220H418M62 60V70l-8 5 16 10-16 10 16 10-8 5V134H207M62 134V170',b,4)+O(238,143,64,a,3)+P('M207 104V181M207 118L241 103M207 163L241 183l-19 1m19-1-8-17',a,6)+rep(y>.25?c.k/5:0,j=>C(245+((w+j/(c.k/5))%1)*167,220,4,a))+T(68,40,fmt(v)+' V',b)+T(328,63,'NPN',a,22)+T(361,258,fmt(y)+' V',b,22)+R(43,170,38,24,b,3)+P('M62 194v14m-16 0h32m-25 6h18',b,2)+T(88,246,'ZENER '+fmt(u,2)+' V',a)
 }else if(i===6){
 s=rep(25,j=>{let z=Math.PI*(1+j/24);return C(235+169*Math.cos(z),219+169*Math.sin(z),j%4===0?7:3,j*10<y?a:b+'77')})+P('M235 219l'+(145*Math.cos(Math.PI*(1+y/250)))+' '+145*Math.sin(Math.PI*(1+y/250)),a,6)+C(235,219,15,b)+T(235,264,fmt(y,1)+' mA',b,25)+T(235,27,'PMOS · '+fmt(v,2)+' V',a)
 }else if(i===7){
 let gap=Math.max(2,65-y*.8);
 s=R(25,80,430,120,b+'22',18)+rep(18,j=>C(37+((t*.4+j/18)%1)*401,140+(j%5-2)*gap*.32,y>1?4:1,a))+R(211,26,58,114-gap,a,6)+R(211,140+gap,58,114-gap,a,6)+T(240,22,'Rs = '+c.k+' Ω',b)+T(240,278,fmt(y,2)+' mA',b,21)
 }else if(i===8){
 s=P(coil(66,90,8,43),a,7)+rep(8,j=>O(88+j*43,70,12+Math.max(0,y)*.049,a+'55'))+P(path(2,n=>275-n*.21),b,3)+pulse(pos(k),275-y*.21,a)+T(240,134,fmt(y,1)+' mA',b,22)
 }else if(i===9){
 s=rep(5,j=>O(145,137,22+j*19,b+'42'))+C(145,137,Math.min(100,Math.max(1,y*.19)),a+'99')+T(145,143,fmt(y,1)+' mA',b,21)+R(320,26,78,220,b+'22',12)+R(320,246-5*v,78,5*v,a,8)+T(359,272,fmt(v,1)+' V',b)+T(142,271,'L = 1 mH',b)
 }else if(i===10){
 s=rep(18,j=>R(28+j*24,235-(j+1)*11,21,(j+1)*11,y>j*10?a:b+'24',3))+T(240,267,'EN '+v+'   /   '+y+' ÷ 180',b,20)
 }else if(i===11){
 s=rep(2,j=>{let z=j?y:u,h=87+j*110;return P('M42 '+h+'H438',b+'55',9)+C(42+z*1.8,h,21,j?a:b)+T(240,h-40,(j?'OUT  ':'SET  ')+z,b,20)})+P('M'+(42+u*1.8)+' 87L'+(42+y*1.8)+' 197',a,2)
 }else if(i===12){
 s=rep(2,j=>{let on=j?u:y,d=j?320:160;return R(d-50,31,100,206,b+'18',23)+R(d-43,on?40:161,86,67,on?a:'#70827c',18)+T(d,263,j?'LOW':'HIGH',b)})+T(240,143,f?'OFF':'·',a,21)
 }else if(i===13){
 s=rep(16,j=>{let z=j*Math.PI/8-Math.PI/2;return C(240+119*Math.cos(z),141+119*Math.sin(z),j===u?9:3,b)})+rep(4,j=>{let z=j*Math.PI/2-Math.PI/2;return C(240+72*Math.cos(z),141+72*Math.sin(z),32,y&(1<<j)?a:'#62538b')+T(240+72*Math.cos(z),147+72*Math.sin(z),'ABCD'[j],bg,20)})+T(240,149,u,b,22)
 }else if(i===14){
 s=rep(96,j=>{let h=43+j%16*26,d=37+Math.floor(j/16)*37;return C(h,d,10,j>k?b+'18':r[j][2]?b:'#fbe3ab')+(j===k?O(h,d,13,a,3):'')})+T(240,270,r.slice(0,k+1).reduce((n,p)=>n+p[2],0)+' / '+(k+1)+' xung',b,20)
 }else if(i===15){
 s=R(30,222-(c.k+24)*1.05,420,25,a+'26')+P(path(1,n=>222-n*1.05),b,3)+rep(96,j=>r[j][2]?R(pos(j),215,3,34,j<=k?a:a+'44'):'')+pulse(pos(k),222-v*1.05,a)+T(240,274,u?'BURST':'SKIP',a,20)
 }else if(i===16){
 s=R(97,75,286,164,b,24)+P('M168 88V63a72 53 0 0 1 144 0v'+(y?25:-14),a,15)+rep(c.k,j=>R(118+j*246/c.k,116,232/c.k,42,j<u?'#c9efad':'#785b43',6))+T(240,207,y?'RESET':'RUN',bg,32)+T(240,268,u+' / '+c.k,b)
 }else if(i===17){
 s=rep(3,j=>{let h=59+80*j,on=y&(1<<j);return T(57,h+5,['I/O','CORE','RF'][j],b)+P('M100 '+h+'H412',on?a:b+'33',7)+C(418,h,20,on?a:b+'33')+(on?rep(6,g=>C(100+310*((w+g/6)%1),h,4,b)):'')})+T(240,274,'WAIT  '+u,b)
 }else if(i===18){
 s=rep(48,j=>{let z=Math.PI*(.75+j/32);return C(240+111*Math.cos(z),143+111*Math.sin(z),5,j<48*y/255?a:b+'28')})+T(240,137,y,a,39)+T(240,171,'I² = '+u,b,20)+T(240,262,f?'TRIP':'RUN',b,22);
 let z=Math.PI*(.75+1.5*c.k/255);s+=C(240+128*Math.cos(z),143+128*Math.sin(z),7,b)
 }else{
 s=rep(3,j=>{let h=62+78*j;return T(60,h+5,['I','EN','RETRY'][j],b,14)+P('M'+r.map((p,m)=>(103+3.48*m)+' '+(h-(j===0?p[1]*.17:p[j===1?2:4]*39))).join('L'),j===1?a:b,2)})+P('M'+(103+3.48*k)+' 15V234','#ffb767',3)+T(240,269,'WAIT  '+u,a,22)
 }
 return svg(s)
}
