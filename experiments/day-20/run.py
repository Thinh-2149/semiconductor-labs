"""Day 20. AC transfer checks against independent small-signal equations."""
from pathlib import Path
import os,math,cmath,shutil,json,subprocess
from concurrent.futures import ThreadPoolExecutor
root=Path(__file__).resolve().parent
os.chdir(root)
exe=os.getenv('NGSPICE') or shutil.which('ngspice')
env=os.environ.copy()
if not exe or not __debug__: raise SystemExit('Use ngspice on PATH and enable assertions')
mos='.model N NMOS (level=1 kp=500u vto=0.5 lambda=0 gamma=0)\nVdd dd 0 5\n'
def circuit(i,k):
    g=.0005
    if i==0:
        return mos+f'I1 0 out dc {k}u\nM1 out out 0 0 N w=10u l=10u\nC1 out 0 100p\nG1 0 out in 0 1m',lambda s:.001/(math.sqrt(2*g*k*1e-6)+s*1e-10)
    if i==1:
        return mos+f'M1 dd in out 0 N w=10u l=10u\nIb out 0 250u\nCl out 0 {k}p',lambda s:g/(g+s*k*1e-12)
    if i==2:
        # Gate node sees Rg, Cgd. KCL at drain gives (1/Rd+sCgd) Vo = (sCgd-gm) Vg
        return mos+f'M1 out a 0 0 N w=10u l=10u\nRg in a 20k\nRd dd out 8k\nCgd a out {k}p',lambda s:(s*k*1e-12-g)/(.000125+s*k*1e-12*(1+20000*(g+.000125)))
    if i==3:
        return mos+f'M1 out in a 0 N w=10u l=10u\nRs a 0 2k\nCs a 0 {k}n\nRd dd out 8k',lambda s:-4/(1+g/(.0005+s*k*1e-9))
    if i==4:
        return f'G1 0 a in out 1m\nRo a 0 1meg\nCc a 0 100p\nEbuf out 0 a 0 1\n* feedback divider below\nRf out b {k-1}k\nRb b 0 1k'.replace('in out','in b'),lambda s:.001/(1e-6+s*1e-10+.001/k)
    if i==5:
        return f'Gphoto 0 a in 0 1u\nEamp out 0 0 a 999\nRf out a 100k\nCf out a {k}p\nCd a 0 1n',lambda s:-999e-6/(.01+s*(1e-9+1000*k*1e-12))
    if i==6:
        return f'L1 in a 1m\nC1 a out 10n\nR1 out 0 {k}',lambda s:k/(k+s*.001+1/(s*1e-8))
    if i==7:
        def z(s):return 1+s*.001+1/(s*k*1e-9)
        return f'R1 in out 100\nL1 out a 1m\nC1 a b {k}n\nResr b 0 1',lambda s:z(s)/(100+z(s))
    if i==8:
        return f'R1 in a {k}k\nC1 a 0 10n\nEplus b 0 a 0 2\nEsub out b 0 in 1',lambda s:(1-s*k*1e-5)/(1+s*k*1e-5)
    return f'R1 in a 10k\nR2 a b 10k\nC1 a out 1n\nC2 b 0 1n\nEamp out 0 b 0 {k}',lambda s:k/(1+(3-k)*s*1e-5+(s*1e-5)**2)
spec=[
('Bias spring','Bias current','µA',[62.5,250,1000],'Follow the pole as diode-connected NMOS bias increases. A 1 mS input converts voltage to current.'),
('Cargo lift','Load','pF',[10,100,500],'A source follower charges the load. Add capacitance and find where the output drops to 0.707 V/V.'),
('Miller bridge','Gate–drain','pF',[1,5,20],'A capacitor feeds the inverted drain swing back to the gate. Compare bandwidth with a 20 kΩ gate drive.'),
('Bypass tunnel','Bypass','nF',[1,10,100],'At high frequency the capacitor shunts the 2 kΩ source resistor. Watch the gain recover from 2 to 4 V/V.'),
('Gain exchange','Target gain','×',[2,10,50],'A single-pole OTA drives an ideal buffer. Compare DC gain × bandwidth for three feedback ratios.'),
('Photon desk','Feedback','pF',[1,5,20],'A 1 µA/V photocurrent drives a transimpedance stage with 1 nF input capacitance. Inspect the feedback pole.'),
('Resonant ridge','Damping','Ω',[20,80,200],'Read across the ridge. More series resistance widens the passband at the same LC center frequency.'),
('Signal eclipse','Trap','nF',[5,10,20],'A series LC branch with 1 Ω loss diverts the signal. Find the deepest sampled dip for each capacitor.'),
('Phase loom','Resistance','kΩ',[1,5,20],'Trace input against output. Unity magnitude is preserved even as phase rotates through −90°.'),
('Peak district','VCVS gain','×',[1,1.586,2.6],'Equal-component Sallen–Key low-pass. Raise stage gain toward 3 and inspect the peak near 15.9 kHz.')]
def test(pair):
    i,k=pair
    name=spec[i][0].lower().replace(' ','-')
    folder=Path(name)/str(k)
    folder.mkdir(parents=True,exist_ok=True)
    body,H=circuit(i,k)
    bias=[0,2,1.5,2,0,0,0,0,0,0][i]
    deck=f'{name} | {k}\nVin in 0 dc {bias} ac 1\n{body}\n.control\nset wr_singlescale\nset wr_vecnames\nset numdgt=12\nac dec 100 10 100meg\nwrdata raw.txt v(out)\nquit\n.endc\n.end\n'
    assert (folder/'source.cir').read_bytes()==deck.encode(), folder
    raw=folder/'raw.txt'
    raw.unlink(missing_ok=True)
    p=subprocess.run([exe,'-n','-b','source.cir'],cwd=folder,env=env,capture_output=True,timeout=40)
    log=(p.stdout+p.stderr).decode(errors='replace')
    (folder/'sim.log').write_bytes(log.encode())
    assert p.returncode==0 and raw.exists() and not any(q in log.lower() for q in ['aborted','error','timestep too small']),log[-500:]
    rows=[list(map(float,r.split())) for r in raw.read_text().splitlines()[1:] if r.strip()]
    assert len(rows)==701
    arr=[]
    errors=[]
    for j,(f,a,b) in enumerate(rows):
        assert math.isclose(f,10**(1+j/100),rel_tol=1e-8)
        x=complex(a,b)
        ref=H(2j*math.pi*f)
        err=abs(x/ref-1)
        assert err<.001,(name,k,f,x,ref,err)
        errors.append(err)
        arr.append([round(20*math.log10(abs(x)),5),round(math.degrees(cmath.phase(x)),5)])
    peak=max(range(len(arr)),key=lambda j:arr[j][0])
    if i<6:
        mark=min(range(701),key=lambda j:abs(arr[j][0]-(arr[0][0]+(3.0103 if i==3 else -3.0103))))
    elif i==7:mark=min(range(701),key=lambda j:arr[j][0])
    elif i==8:mark=min(range(701),key=lambda j:abs(arr[j][1]+90))
    elif i==9 and peak==0:mark=min(range(701),key=lambda j:abs(arr[j][0]-arr[0][0]+3.0103))
    else:mark=peak
    print('PASS',name,k,len(arr),'max relative error %.4g'%max(errors),'marker %.5g Hz'%rows[mark][0])
    return dict(data=arr,deck=deck,mark=mark,value=k)
with ThreadPoolExecutor(5) as pool:
    results=list(pool.map(test,[(i,k) for i,s in enumerate(spec) for k in s[3]]))
labs=[]
for i,(name,label,unit,ks,desc) in enumerate(spec):
    cases=results[i*3:i*3+3]
    marks=[c['mark'] for c in cases]
    if i<6 or i in (7,8):
        assert (marks[0]<marks[1]<marks[2] if i==0 else marks[0]>marks[1]>marks[2])
    if i==6:
        widths=[sum(v[0]>-3.0103 for v in c['data']) for c in cases]
        assert widths[0]<widths[1]<widths[2] and len(set(marks))==1
    if i==9:assert max(x[0] for x in cases[2]['data'])>15 and marks[2]>300
    labs.append(dict(name=name,label=label,unit=unit,desc=desc,cases=cases))
Path('data.json').write_text(json.dumps(labs,separators=(',',':')))
print('PASS 10 designs / 30 sweeps / 21030 complex comparisons')
