"""Generate, simulate and check ten sensor front ends. Python 3.10+, ngspice."""
import os,shutil,subprocess,math,json,csv,hashlib
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
root=Path(__file__).resolve().parent
out=Path(os.getenv('DAY16_OUTPUT',root/'labs'))
exe=os.getenv('NGSPICE') or shutil.which('ngspice')
env=os.environ.copy()
if not exe or not __debug__: raise SystemExit('Use ngspice on PATH and enable assertions')
spec=[
('photo-tia','Mắt quang','Điện trở hồi tiếp','kΩ',[10,22,47],'Dòng quang','µA','Điện áp ra','V','Vout tại 40 µA','Tăng dòng quang để quan sát mạch chuyển dòng thành áp. Op-amp có độ lợi 100.000, bỏ qua giới hạn nguồn.'),
('solar-mpp','Đón nắng','Dòng phát','mA',[5,10,20],'Điện áp tải','V','Công suất','mW','Công suất cực đại','Quét điện áp trên pin một diode. Tìm điểm thu nhiều công suất nhất trước khi dòng qua diode tăng nhanh.'),
('bjt-ctat','Nhiệt kế silicon','Dòng phân cực','µA',[5,25,125],'Nhiệt độ','°C','VBE','mV','VBE tại 25 °C','BJT mắc diode với dòng không đổi. Khi nóng lên, điện áp base–emitter giảm.'),
('delta-vbe-ptat','Hai transistor','Tỉ số dòng','×',[2,4,8],'Nhiệt độ','°C','ΔVBE','mV','ΔVBE tại 25 °C','Hai BJT giống nhau nhận hai dòng khác nhau. Hiệu điện áp tăng theo nhiệt độ tuyệt đối.'),
('strain-quarter','Cầu biến dạng','Hệ số gauge','×',[1.6,2,2.4],'Biến dạng','µε','Điện áp lệch','mV','Độ lệch tại +1000 µε','Cầu Wheatstone 3,3 V có một nhánh 350 Ω thay đổi. Kéo và nén làm đảo dấu điện áp vi sai.'),
('hall-polarity','La bàn Hall','Dòng kích','mA',[1,3,5],'Từ trường','mT','Điện áp Hall','mV','Điện áp tại +100 mT','Mô hình Hall tuyến tính 100 V/(A·T) có điện trở ra 1 kΩ và tải 9 kΩ. Đảo từ trường để đổi cực.'),
('piezo-relax','Nhịp gõ','Điện trở xả','MΩ',[1,2,5],'Thời gian','ms','Điện áp','mV','Đỉnh sau cú gõ','Xung dòng 1 µA trong 0,1 ms nạp tụ áp điện 1 nF. Điện trở song song quyết định tốc độ xả.'),
('touch-rc','Dấu chạm','Điện dung tổng','pF',[10,25,50],'Thời gian','µs','Điện áp','V','Thời gian đến 50%','Điện cực chạm được mô hình hóa bằng tụ nạp qua 100 kΩ. Tụ lớn hơn làm trễ ngưỡng 1,65 V.'),
('ntc-beta','Hạt nhiệt NTC','Hằng số B','K',[3200,3950,4400],'Nhiệt độ','°C','Áp phân chia','V','Điện áp tại 80 °C','NTC 10 kΩ tại 25 °C nằm dưới điện trở 10 kΩ. Thay B để xem độ cong của đáp ứng.'),
('rtd-leads','Dây đo Pt100','Mỗi dây','Ω',[0,1,3],'Nhiệt độ','°C','Điện áp hai dây','mV','Điện áp tại 0 °C','Pt100 tuyến tính 0,385 Ω/°C được kích bằng 1 mA. Hai dây dẫn cộng thêm điện áp và gây sai số nhiệt độ.')]
def circuit(i,k):
    cmd='dc Vin -1000 1000 5'
    body=''
    sig='v(out)'
    if i==0:
        body=f'Iph n 0 0\nRf out n {k}k\nEamp out 0 0 n 100k'
        cmd='dc Iph 0 40u 100n'
    elif i==1:
        body=f'Iph 0 p {k}m\nDcell p 0 PV\n.model PV D(IS=1e-10 N=1.2)\nVload p 0 0'
        cmd='dc Vload 0 .64 .001'
        sig='i(Vload)'
    elif i in [2,3]:
        body=f'.model M NPN(IS=1e-15 BF=200)\nI1 0 out {k if i==2 else 10*k}u\nQ1 out out 0 M'
        if i==3:
            body+='\nI2 0 ref 10u\nQ2 ref ref 0 M'
            sig='v(out,ref)'
        cmd='dc temp -20 100 .5'
    elif i==4:
        body=f'Vin in 0 0\nVdd dd 0 3.3\nR1 dd a 350\nR2 a 0 350\nR3 dd b 350\nR4 b 0 R=350*(1+{k}*v(in)*1e-6)'
        sig='v(b,a)'
    elif i==5:
        body=f'Vin in 0 0\nIb 0 bias {k}m\nVprobe bias 0 0\nBh src 0 V=100*i(Vprobe)*v(in)*1e-3\nRo src out 1k\nRl out 0 9k'
        cmd='dc Vin -100 100 .5'
    elif i==6:
        body=f'Ihit 0 out PULSE(0 1u 0 1n 1n 100u 20m)\nCp out 0 1n\nRp out 0 {k}meg'
        cmd='tran 5u 10m'
    elif i==7:
        body=f'Vstep src 0 PULSE(0 3.3 0 1n 1n 30u 60u)\nR src out 100k\nC out 0 {k}p'
        cmd='tran 10n 20u'
    else:
        cmd='dc Vin 0 100 .25'
        body='Vin in 0 0\n'
        if i==8: body+=f'Vdd dd 0 3.3\nRtop dd out 10k\nRntc out 0 R=10000*exp({k}*(1/(v(in)+273.15)-1/298.15))'
        else: body+=f'Iexc 0 out 1m\nRw1 out a {k or "1u"}\nRpt a b R=100+0.385*v(in)\nRw2 b 0 {k or "1u"}'
    body="\n".join(line.replace(" R="," R={")+"}" if " R=" in line else line for line in body.splitlines())
    return f"""* {spec[i][0]} | {k}
{body}
.temp 27
.options reltol=1e-7 abstol=1e-14
.control
set wr_singlescale
set wr_vecnames
{cmd}
wrdata raw.txt {sig}
quit
.endc
.end
"""
def measure(i,k,raw):
    points=[]
    for x,y in raw:
        if i==1:y*=x*1000
        else:y*=[1,1,1000,1000,1000,1000,1000,1,1,1000][i]
        x*={0:1e6,6:1000,7:1e6}.get(i,1)
        if i==1 and y<0:break
        assert math.isfinite(x+y)
        points.append([round(x,9),round(y,8)])
    assert len(points)>200
    def near(x):return min(points,key=lambda p:abs(p[0]-x))[1]
    idx=max(range(len(points)),key=lambda j:points[j][1]) if i in [1,6] else min(range(len(points)),key=lambda j:abs(points[j][0]-[40,0,25,25,1000,100,0,0,80,0][i]))
    if i==7:idx=next(j for j,p in enumerate(points) if p[1]>=1.65)
    v=points[idx][0 if i==7 else 1]
    if i==0:assert abs(v-.04*k)<.0001 and near(0)==0
    if i==1:
        assert .38<points[idx][0]<.59 and points[-1][1]<v*.1
        for x,y in points:assert abs(y-x*(k-1e-7*math.expm1(x/(1.2*8.617333e-5*300.15))))<.001
    if i==2:assert 520<v<750 and -3<(near(100)-near(-20))/120<-1
    if i==3:assert all(abs(y-.08617333*(x+273.15)*math.log(k))<.002 for x,y in points)
    if i==4:assert all(abs(y-1650*k*x*1e-6/(2+k*x*1e-6))<1e-5 for x,y in points)
    if i==5:assert all(abs(y-.09*k*x)<1e-5 for x,y in points)
    if i==6:assert abs(v-1000*k*(1-math.exp(-.1/k)))<.02 and abs(near(.1+k)-v/math.e)<.3
    if i==7:assert abs(v-.1*k*math.log(2))<.012 and near(20)>3.23
    if i==8:assert abs(near(25)-1.65)<1e-5 and abs(v-3.3/(1+math.exp(k*(1/298.15-1/353.15))))<1e-5
    if i==9:assert all(abs(y-(100+.385*x+2*k))<.0001 for x,y in points)
    return points,idx,v
def run(i):
    slug,name,knob,unit,values,axis,xu,signal,yu,label,note=spec[i]
    cases=[]
    for j,k in enumerate(values):
        path=out/slug/str(j+1)
        path.mkdir(parents=True,exist_ok=True)
        deck=circuit(i,k)
        assert (root/slug/str(j+1)/'source.cir').read_text(encoding='utf8')==deck
        (path/'source.cir').write_bytes(deck.encode())
        raw=path/'raw.txt'
        raw.unlink(missing_ok=True)
        r=subprocess.run([exe,'-n','-b','source.cir'],cwd=path,env=env,capture_output=True,timeout=20)
        log=(r.stdout+r.stderr).decode(errors='replace')
        (path/'run.log').write_bytes(log.encode())
        assert not r.returncode and 'error' not in log.lower() and raw.exists(),log[-500:]
        points,idx,v=measure(i,k,[list(map(float,q.split())) for q in raw.read_text().splitlines()[1:] if q.strip()])
        with (path/'trace.csv').open('w',encoding='utf8',newline='') as f:
            csv.writer(f).writerows([[axis+' ('+xu+')',signal+' ('+yu+')'],*points])
        cases.append(dict(k=k,p=points,idx=idx,v=v,deck=deck))
    scores=[c['v'] for c in cases]
    assert all((a>b if i==8 else a<b) for a,b in zip(scores,scores[1:])),scores
    print(slug,'PASS',scores)
    return dict(id=i,slug=slug,name=name,knob=knob,unit=unit,axis=axis,xu=xu,signal=signal,yu=yu,label=label,note=note,cases=cases)
if __name__=='__main__':
    with ThreadPoolExecutor(3) as pool:labs=list(pool.map(run,range(10)))
    (out/'results.json').write_text(json.dumps(labs,ensure_ascii=False,separators=(',',':')),encoding='utf8')
    print('samples',sum(len(c['p']) for lab in labs for c in lab['cases']))

