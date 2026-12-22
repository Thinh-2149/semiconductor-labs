"""Ten introductory power circuits. Reproduce with Python 3.10+ and ngspice."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import shutil,os,math,subprocess,csv,json
root=Path(__file__).resolve().parent
exe=os.getenv('NGSPICE') or shutil.which('ngspice')
env=os.environ.copy()
if not exe or not __debug__: raise SystemExit('Use ngspice on PATH and enable assertions')
spec=[
 ('half-wave-store','Nửa chu kỳ','Tụ lọc','µF',[1,4.7,10],'Gợn áp','V','Một diode nạp tụ từ nguồn sin 1 kHz. Tụ cấp dòng cho tải 1 kΩ giữa hai đỉnh. Đo gợn trong hai chu kỳ cuối.'),
 ('diode-bridge','Cầu bốn diode','Tụ lọc','µF',[1,4.7,10],'Gợn áp','V','Cầu toàn sóng dùng cả hai bán kỳ để nạp tụ. So sánh với chỉnh lưu nửa sóng cùng nguồn và tải.'),
 ('peak-memory','Nhớ đỉnh','Tải','kΩ',[10,33,100],'Áp còn lại','V','Một xung 4 V nạp tụ 100 nF qua diode. Sau khi xung tắt, tải xả tụ. Đọc điện áp ở 2 ms.'),
 ('greinacher','Bơm điện tích','Biên độ','V',[2,3,4],'Đỉnh đầu ra','V','Mạch nhân đôi Greinacher dịch mức bằng tụ bơm, sau đó nạp tụ đầu ra qua diode thứ hai.'),
 ('zener-knee','Đầu gối Zener','Điện trở nối tiếp','Ω',[150,330,680],'Áp ở 9 V','V','Quét nguồn 0–12 V qua điện trở tới diode Zener 5,1 V và tải 2 kΩ. Tìm vùng điện áp ra ít thay đổi.'),
 ('pass-regulator','Tầng nối tiếp BJT','Dòng tải','mA',[5,25,50],'Áp ở 10 V','V','Transistor NPN đệm mốc Zener. Tăng tải làm VBE lớn hơn và điện áp đầu ra giảm. Dòng tải được giới hạn khi điện áp còn thấp.'),
 ('pmos-inrush','Dòng nạp ban đầu','Điện trở gate','kΩ',[1,5,20],'Đỉnh dòng','mA','PMOS nạp tụ 1 µF. Gate có tụ 10 nF. Tăng điện trở để mở transistor chậm hơn và giảm dòng đỉnh.'),
 ('bjt-fold-limit','Giới hạn dòng BJT','Điện trở cảm biến','Ω',[10,22,47],'Dòng ở 5 V','mA','Transistor thứ hai rút dòng base khi điện áp trên điện trở cảm biến tăng. Quét điện áp kích và theo dõi dòng tải.'),
 ('buck-inductor','Cuộn cảm buck','Điện cảm','µH',[47,100,220],'Gợn dòng','mA','Khóa lý tưởng đóng 50% ở 100 kHz. Cuộn cảm tiếp tục cấp tải khi khóa mở. Đo dòng đỉnh–đỉnh ở hai chu kỳ cuối.'),
 ('flyback-decay','Xả năng lượng cuộn dây','Điện trở xả','Ω',[10,33,68],'Thời gian về 10%','µs','Ngắt khóa sau 100 µs. Diode và điện trở dẫn dòng hồi tiếp. Điện trở cao xả nhanh hơn và làm tăng điện áp trên khóa.')]
def deck(i,k):
    cmd='tran 2u 12m'
    sig='v(in) v(out)'
    if i==0:
        body=f"""Vs in 0 sin(0 5 1k)
Rs in p 5
D1 p out D
Cl out 0 {k}u
Rl out 0 1k"""
    if i==1:
        body=f"""Vs in n sin(0 5 1k)
Rbias1 in 0 10meg
Rbias2 n 0 10meg
Rs in p 5
D1 p out D
D2 n out D
D3 0 p D
D4 0 n D
Cl out 0 {k}u
Rl out 0 1k"""
        sig='v(in,n) v(out)'
    if i==2:
        body=f"""Vs in 0 PULSE(0 4 100u 1u 1u 100u 5m)
Rs in p 20
D1 p out D
Ch out 0 100n
Rl out 0 {k}k"""
        cmd='tran 1u 2m'
    if i==3:
        body=f"""Vs in 0 sin(0 {k} 1k)
Rs in p 10
Cp p mid 1u
D1 0 mid D
D2 mid out D
Co out 0 1u
Rl out 0 100k"""
    if i in [4,5]:
        cmd='dc Vs 0 12 .025'
        body=f"""Vs in 0 0
Rs in ref {k if i==4 else 330}
Dz 0 ref Z"""
        if i==4:
            body+='\nRl ref 0 2k'
            sig='v(in) v(ref)'
        else:
            body+=f"""
Qpass in ref out N
Bload out 0 I={k}m*tanh(v(out)/0.25)
Rleak out 0 1meg"""
    if i==6:
        body=f"""Vs dd 0 5
Vgate in 0 pulse(5 0 10u 50n 50n 2m 4m)
Rg in g {k}k
Cg g 0 10n
Mp d g dd dd P W=400u L=1u
Rwire d out 1
Co out 0 1u
Rl out 0 10k"""
        cmd='tran 100n 1m'
        sig='v(out) i(Vs)'
    if i==7:
        body=f"""Vs in 0 0
Vdd dd 0 5
Rl dd load 20
Q1 load b e N
Rs e 0 {k}
Rb in b 2k
Q2 b e 0 N"""
        cmd='dc Vs 0 5 .01'
        sig='v(in) i(Vdd)'
    if i==8:
        body=f"""Vs dd 0 5
Vc in 0 pulse(0 5 0 5n 5n 4.995u 10u)
S1 dd sw in 0 SW
D1 0 sw D
L1 sw out {k}u
Co out 0 1u
Rl out 0 5"""
        cmd='tran 20n 500u 450u'
        sig='v(out) i(L1)'
    if i==9:
        body=f"""Vs dd 0 5
Vc in 0 pulse(5 0 100u 5n 5n 2m 4m)
L1 dd sw 1m ic=0
S1 sw 0 in 0 SW
D1 sw r D
Rfree r dd {k}"""
        cmd='tran 100n 350u uic'
        sig='v(sw) i(L1)'
    if i in (0,1):sig+=' i(Vs)'
    if i==3:sig+=' v(mid)'
    if i==5:sig+=' v(ref)'
    return f"""* {spec[i][0]} {k}
{body}
.model D D(IS=1n N=1.2 RS=.1)
.model Z D(BV=5.1 IBV=1m RS=2)
.model N NPN(IS=1e-14 BF=120)
.model P PMOS(LEVEL=1 VTO=-.7 KP=100u)
.model SW SW(Ron=.05 Roff=1e9 Vt=2.5 Vh=.1)
.options reltol=1e-6
.temp 27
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
    rows=[]
    for row in raw:
        t,x,y,*extra=row
        t*=1 if i in (4,5,7) else 1e6 if i>=6 else 1000
        y*= -1000 if i in (6,7) else 1000 if i>=8 else 1
        assert math.isfinite(t+x+y)
        rows.append([round(t,7),round(x,7),round(y,7)]+[round(z*(-1000 if i<2 else 1),7) for z in extra])
    assert len(rows)>350
    def near(t):return min(range(len(rows)),key=lambda j:abs(rows[j][0]-t))
    def peak(start):return max(range(start,len(rows)),key=lambda j:rows[j][2])
    if i in (0,1,8):
        start=near(480 if i==8 else 10)
        idx=peak(start)
        v=rows[idx][2]-min(q[2] for q in rows[start:])
        if i<2:
            assert 3.2<rows[idx][2]<5 and 0<v<4
            vals=rows[start:]
            assert sum(vals[j-1][2]<vals[j][2]>=vals[j+1][2] for j in range(1,len(vals)-1))==(2 if i==0 else 4)
        else:
            assert 1.7<rows[idx][1]<2.7 and abs(v-2.8*5000/k)<.20*v
    elif i==2:
        idx=len(rows)-1;v=rows[idx][2]
        assert abs(v-rows[near(.21)][2]*math.exp(-1.79/(k*.1)))<.005
    elif i==3:
        idx=peak(near(10));v=rows[idx][2]
        assert 2*k-1.45<v<2*k-.35
    elif i==4:
        idx=near(9);v=rows[idx][2]
        assert 5<v<5.4 and abs(rows[near(2)][2]-4000/(2000+k))<.005 and rows[-1][2]-v<.2
    elif i==5:
        idx=near(10);v=rows[idx][2]
        assert 4.1<v<4.65 and abs(rows[-1][2]-v)<.12
    elif i==6:
        idx=peak(0);v=rows[idx][2]
        charge=sum((b[0]-a[0])*(a[2]+b[2])/2000 for a,b in zip(rows,rows[1:]))
        assert 4.8<rows[-1][1]<5.01 and 4.8<charge<5.6 and 1<v<500
    elif i==7:
        idx=len(rows)-1;v=rows[idx][2]
        assert .55<v*k/1000<.78 and rows[near(.3)][2]<.01
    elif i==9:
        h=near(100)
        assert abs(rows[h][2]-500)<4
        idx=next(j for j in range(h,len(rows)) if rows[j][2]<=rows[h][2]*.1)
        v=rows[idx][0]-100
        assert 0<v<1000*math.log(10)/k and abs(max(r[1] for r in rows)-(5+.5*k+.65))<.5
    picks=sorted({near(10.25),near(10.75)}|{round(j*(len(rows)-1)/299) for j in range(300)}|{idx,peak(0),max(range(len(rows)),key=lambda j:rows[j][1])})
    return rows,dict(k=k,rows=[rows[j] for j in picks],idx=picks.index(idx),value=round(v,5))
def run(i):
    slug,title,control,unit,values,metric,scale,note=spec[i]
    d=root/'day18'/slug;cases=[]
    labels=['Vin · V','Vout · V']
    if i>=6:labels=[['Vout · V','Dòng · mA'],['Kích · V','Tải · mA'],['Vout · V','IL · mA'],['Vkhóa · V','IL · mA']][i-6]
    if i in (0,1):labels.append('Iac · mA')
    if i==3:labels.append('Vmid · V')
    if i==5:labels.append('Vref · V')
    labels.insert(0,'Quét · V' if i in (4,5,7) else 't · µs' if i>=6 else 't · ms')
    for n,k in enumerate(values):
        folder=d/str(n+1);folder.mkdir(exist_ok=True,parents=True)
        text=deck(i,k);assert (folder/'source.cir').read_bytes()==text.encode()
        raw=folder/'raw.txt';raw.unlink(missing_ok=True)
        proc=subprocess.run([exe,'-n','-b','source.cir'],cwd=folder,env=env,capture_output=True,timeout=40)
        log=(proc.stdout+proc.stderr).decode(errors='replace')
        (folder/'sim.log').write_bytes(log.encode())
        assert proc.returncode==0 and raw.exists() and not any(q in log.lower() for q in ['aborted','error','timestep too small']),log[-500:]
        rows,c=measure(i,k,[list(map(float,r.split())) for r in raw.read_text().splitlines()[1:] if r.strip()])
        with (folder/'trace.csv').open('w',newline='',encoding='utf8') as f:csv.writer(f).writerows([labels,*rows])
        c.update(source=text,count=len(rows));cases.append(c)
    vals=[c['value'] for c in cases]
    assert all((a<b if i in (2,3) else a>b) for a,b in zip(vals,vals[1:])),(slug,vals)
    print('PASS',slug,vals,flush=True)
    (d/'README.md').write_text(f'# {title}\n\n{note}\n\n'+''.join(f"- {control} {c['k']} {unit} → {metric} {c['value']} {scale}\n" for c in cases)+'\nRun ngspice -n -b source.cir in each case folder. Full checks in analog.py.\n',encoding='utf8')
    return dict(i=i,title=title,slug=slug,control=control,unit=unit,metric=metric,scale=scale,note=note,labels=labels,cases=cases)
if __name__=='__main__':
    with ThreadPoolExecutor(3) as pool:labs=list(pool.map(run,range(10)))
    assert all(a['value']>b['value'] for a,b in zip(labs[0]['cases'],labs[1]['cases']))
    print('samples',sum(c['count'] for l in labs for c in l['cases']))
    (root/'day18/data.json').write_text(json.dumps(labs,ensure_ascii=False),encoding='utf8')

