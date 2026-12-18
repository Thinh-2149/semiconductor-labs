"""Reproduce all thirty ngspice sweeps and run circuit-specific assertions."""
import csv
import json
import math
import os
import shutil
import subprocess
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

ROOT = Path(__file__).resolve().parent
OUT = Path(os.getenv('DAY15_OUTPUT', ROOT/'studies')).resolve()
spice = os.getenv('NGSPICE') or shutil.which('ngspice')
env = os.environ.copy()
if not spice: raise SystemExit('Install ngspice or set NGSPICE')
studies = [
 ('mirror-ratio','Tỉ lệ gương dòng','Wout / Wref','×',[0.5,1,2],'Vout (V)','Iout (µA)','Iout tại 1,2 V','µA','Thay bề rộng nhánh ra. Dòng chuẩn là 40 µA, hai MOS cùng chiều dài kênh.'),
 ('mirror-compliance','Ngưỡng làm việc của gương dòng','Iref','µA',[20,50,100],'Vout (V)','Iout (µA)','Vout đầu tiên đạt 99% Iref','V','Tìm điện áp nhỏ nhất để gương dòng bám dòng chuẩn trong sai số 1%.'),
 ('pair-steering','Chia dòng vi sai','Itail','µA',[40,80,160],'ΔVin (mV)','I trái (µA)','Độ dốc I trái ở 0 mV','µS','Hai cổng lệch nhau quanh 1 V. Dòng đuôi lý tưởng chia giữa hai nhánh.'),
 ('pair-common-mode','Dải điện áp đồng pha','Vbias','V',[0.6,0.7,0.8],'Vcm (V)','I đuôi (µA)','Vcm đầu tiên đạt 95% dòng cuối','V','Tăng đồng thời điện áp hai cổng và tìm lúc transistor đuôi cấp gần đủ dòng.'),
 ('source-follower-load','Bám nguồn dưới tải','RL','kΩ',[5,15,45],'Vin (V)','Vout (V)','Vout tại Vin = 1,5 V','V','Đọc sụt áp giữa gate và source khi tải điện trở thay đổi.'),
 ('common-source-gain','Khuếch đại nguồn chung','RD','kΩ',[3,6,9],'Vin (V)','Vout (V)','Độ lợi tại Vin = 0,8 V','V/V','Đo độ dốc quanh điểm phân cực bằng hai mẫu lân cận. Độ lợi âm cho thấy đảo pha.'),
 ('rc-wire-flight','Trễ đường dây RC','R dây','Ω',[200,600,1200],'t (ns)','V cuối dây (V)','Trễ qua mức 50%','ps','So hai lần vượt 0,9 V ở đầu vào và đầu ra của dây có tải 200 fF.'),
 ('capacitive-crosstalk','Xuyên nhiễu điện dung','Cc','fF',[10,35,80],'t (ns)','V nhiễu (mV)','Đỉnh xung dương','mV','Một đường chuyển mức 1,8 V ghép điện dung sang đường bên cạnh có tải 100 fF và 2 kΩ.'),
 ('decap-pulse','Tụ cục bộ và sụt áp','Cdec','nF',[0.2,1,5],'t (ns)','Sụt áp (mV)','Sụt áp cực đại','mV','Tải hút xung 40 mA qua điện trở nguồn 2 Ω. Đo mức sụt áp trên đường cấp 1,8 V.'),
 ('ground-bounce','Xung trên đường mass','L hồi','nH',[0.5,1,2],'t (ns)','V mass (mV)','Đỉnh khi dòng tăng','mV','Dòng tăng 20 mA trong 0,5 ns rồi giảm. Đổi điện cảm đường hồi để xem cả hai cực tính.'),
]

def netlist(i,x):
    mos = '.model N NMOS (LEVEL=1 VTO=0.5 KP=200u GAMMA=0 LAMBDA=0)'
    sweep = 'dc VIN 0 1.8 .005'
    signals = 'v(out)'
    if i in (0,1):
        current = 40 if i==0 else x
        width = 4*x if i==0 else 4
        circuit = f"""Iref 0 ref {current}u
Mref ref ref 0 0 N W=4u L=1u
Mout out ref 0 0 N W={width}u L=1u
VIN out 0 0"""
        signals = 'i(VIN) v(ref)'
    elif i in (2,3):
        circuit = """VL supply left 0
VR supply right 0
VD supply 0 1.8
ML left gl tail 0 N W=4u L=1u
MR right gr tail 0 N W=4u L=1u
VIN in 0 0
"""
        if i==2:
            circuit += f"""Bleft gl 0 V=1+v(in)/2
Bright gr 0 V=1-v(in)/2
I0 tail 0 {x}u"""
            sweep='dc VIN -.4 .4 .002'
        else:
            circuit += f"""El gl 0 in 0 1
Er gr 0 in 0 1
Vbias bias 0 {x}
Mt tail bias 0 0 N W=4u L=1u"""
        signals='i(VL) i(VR) v(tail)'
    elif i in (4,5):
        circuit = 'VD d 0 1.8\nVIN in 0 0\n'
        circuit += (f'M1 d in out 0 N W=4u L=1u\nRL out 0 {x}k' if i==4 else
                    f'M1 out in 0 0 N W=4u L=1u\nRD d out {x}k')
    else:
        sweep='tran 5p 8n 0 5p'
        if i in (6,7):
            circuit='Vin in 0 PULSE(0 1.8 1n 20p 20p 3n 10n)\n'
            circuit += (f'Rw in out {x}\nCload out 0 200f' if i==6 else
                        f'Cc in out {x}f\nCv out 0 100f\nRv out 0 2k')
            signals='v(out) v(in)'
        elif i==8:
            circuit=f"""Vdd dd 0 1.8
Rs dd out 2
Cdec out 0 {x}n
Iload out 0 PULSE(0 40m 1n 100p 100p 2n 12n)"""
        else:
            circuit=f"""Istep 0 out PULSE(0 20m 1n .5n .5n 2n 12n)
Lret out 0 {x}n"""
    return f"""* {studies[i][0]}
{circuit}
{mos}
.temp 27
.options reltol=1e-6
.control
set wr_singlescale
set wr_vecnames
{sweep}
wrdata trace.txt {signals}
quit
.endc
.end
"""

def crossing(rows,col):
    for a,b in zip(rows,rows[1:]):
        if a[col]<.9<=b[col]:
            return a[0]+(.9-a[col])*(b[0]-a[0])/(b[col]-a[col])
    raise AssertionError('No crossing')

def measure(i,x,raw):
    curve=[]
    for t,y,*more in raw:
        if i in (0,1):
            y *= -1e6
        elif i==2:
            assert abs((y+more[0])*1e6-x)<.002
            t,y=t*1000,y*1e6
        elif i==3:
            assert abs(y-more[0])<1e-8
            y=(y+more[0])*1e6
        elif i>=6:
            t*=1e9
            if i==8:
                y=1.8-y
            if i!=6:
                y*=1000
        curve.append([round(t,7),round(y,7)])
    def at(t):
        return min(curve,key=lambda p:abs(t-p[0]))[1]
    if i==0:
        value=at(1.2)
        assert abs(value-40*x)<.001
    elif i==1:
        value=next(t for t,y in curve if y>=.99*x)
        assert abs(value-.9*math.sqrt(2*x/800))<.006
    elif i==2:
        value=(at(2)-at(-2))*250
        assert abs(at(0)-x/2)<.001 and abs(value-math.sqrt(800*x)/2)<.05
    elif i==3:
        final=curve[-1][1]
        assert abs(final-400*(x-.5)**2)<.01
        value=next(t for t,y in curve if y>=.95*final)
    elif i==4:
        value=at(1.5)
        assert 0<value<1 and abs(value*1000/x-400*(1-value)**2)<.002
    elif i==5:
        value=(at(.805)-at(.795))/.01
        assert abs(value+.24*x)<.001
    elif i==6:
        value=(crossing(raw,1)-crossing(raw,2))*1e12
        assert abs(value-math.log(2)*x*.2)<1
    elif i==7:
        value=max(y for _,y in curve)
        assert min(y for _,y in curve)<-.98*value and 0<value<1800*x/(100+x)
    elif i==8:
        value=max(y for _,y in curve)
        assert 80*(1-math.exp(-2/(2*x)))<value<80*(1-math.exp(-2.2/(2*x)))
    else:
        value=at(1.25)
        assert abs(value-40*x)<.01 and abs(at(3.75)+value)<.01
    return round(value,5),curve

def run(i):
    slug,title,control,unit,values,axis,signal,metric,scale,note=studies[i]
    cases=[]
    for n,x in enumerate(values):
        path=OUT/slug/f'case-{n+1}'
        path.mkdir(parents=True,exist_ok=True)
        deck=netlist(i,x)
        assert (ROOT/slug/f'case-{n+1}.cir').read_text(encoding='utf-8') == deck
        (path/'circuit.cir').write_text(deck,encoding='utf-8')
        (path/'trace.txt').unlink(missing_ok=True)
        proc=subprocess.run([spice,'-n','-b','circuit.cir'],cwd=path,env=env,capture_output=True,timeout=30)
        log=(proc.stdout+proc.stderr).decode(errors='replace')
        (path/'simulation.log').write_text(log,encoding='utf-8')
        assert proc.returncode==0 and 'aborted' not in log and 'Error' not in log,(slug,log)
        raw=[list(map(float,line.split())) for line in (path/'trace.txt').read_text().splitlines()[1:] if line.strip()]
        assert len(raw)>300 and all(math.isfinite(v) for row in raw for v in row)
        value,curve=measure(i,x,raw)
        with (path/'curve.csv').open('w',encoding='utf-8',newline='') as f:
            csv.writer(f).writerows([[axis,signal],*curve])
        cases.append(dict(x=x,value=value,curve=curve,deck=deck))
    results=[c['value'] for c in cases]
    assert all((a>b if i in (5,8) else a<b) for a,b in zip(results,results[1:])),slug
    print(slug,results,'PASS',flush=True)
    return dict(id=i,slug=slug,title=title,control=control,unit=unit,axis=axis,signal=signal,metric=metric,
                scale=scale,note=note,cases=cases)

if __name__=='__main__':
    with ThreadPoolExecutor(max_workers=3) as pool:
        labs=list(pool.map(run,range(10)))
    (OUT/'results.json').write_text(json.dumps(labs,ensure_ascii=False),encoding='utf-8')
    print('Total samples',sum(len(c['curve']) for lab in labs for c in lab['cases']))
