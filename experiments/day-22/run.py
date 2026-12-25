"""Static CMOS cell characterization. Times in ps, output in V."""
from pathlib import Path
import os,math,shutil,json,subprocess,bisect,csv
from concurrent.futures import ThreadPoolExecutor
root=Path(__file__).resolve().parent
os.chdir(root)
exe=os.getenv('NGSPICE') or shutil.which('ngspice')
env=os.environ.copy()
if not exe or not __debug__:raise SystemExit('Use ngspice on PATH and enable assertions')
# Series/parallel syntax describes NMOS conduction. PMOS uses the dual.
def S(*xs):return ('series',xs)
def P(*xs):return ('parallel',xs)
cells=[
('NAND2','The stack','¬(A · B)',2,S('A','B'),lambda a,b:not all([a,b])),
('NOR2','Twin gates','¬(A + B)',2,P('A','B'),lambda a,b:not any([a,b])),
('AOI21','Side door','¬(A · B + C)',3,P(S('A','B'),'C'),lambda a,b,c:c==0 and a+b<2),
('OAI21','Interlock','¬((A + B) · C)',3,S(P('A','B'),'C'),lambda a,b,c:c==0 or a+b==0),
('AOI22','Crossroads','¬(A · B + C · D)',4,P(S('A','B'),S('C','D')),lambda a,b,c,d:a+b<2 and c+d<2),
('OAI22','Switchyard','¬((A + B) · (C + D))',4,S(P('A','B'),P('C','D')),lambda a,b,c,d:min(a+b,c+d)==0),
('XOR2','Opposites','A ⊕ B',2,P(S('A','B'),S('nA','nB')),lambda a,b:a!=b),
('XNOR2','Echo','¬(A ⊕ B)',2,P(S('A','nB'),S('nA','B')),lambda a,b:a==b),
('MAJ3','The council','AB + AC + BC',3,P(S('nA','nB'),S('nA','nC'),S('nB','nC')),lambda *x:sum(x)>=2),
('PAR3','Odd orbit','A ⊕ B ⊕ C',3,P(S('nA','nB','nC'),S('nA','B','C'),S('A','nB','C'),S('A','B','nC')),lambda *x:sum(x)%2)]
def deck(i,load):
    name,_,_,n,net,oracle=cells[i]
    lines=[f'{name} | {load} fF | educational models','Vdd dd 0 1.8','.model nn nmos(level=1 kp=180u vto=0.45 lambda=0.025 gamma=0.3 phi=0.7)','.model pp pmos(level=1 kp=90u vto=-0.45 lambda=0.025 gamma=0.3 phi=0.7)']
    gray=[format(j^(j>>1),f'0{n}b') for j in range(2**n)]
    for k,key in enumerate('ABCD'[:n]):
        vs=['0 '+str(1.8*int(gray[-1][k]))]
        for j,bits in enumerate(gray):
            t=1000+3000*j
            if bits[k]!=gray[j-1][k]:vs.extend([f'{t}p {1.8*int(gray[j-1][k])}',f'{t+60}p {1.8*int(bits[k])}'])
        lines.append(f'V{key} {key} 0 PWL('+' '.join(vs)+')')
    devices=[];nodes=[]
    def mos(y,x,z,p):
        bulk,model,w=('dd','pp',2) if p else ('0','nn',1)
        devices.append(f'M{len(devices)+1} {y} {x} {z} {bulk} {model} W={w}u L=0.18u')
    def make(node,y,z,p):
        if type(node)==str:mos(y,node,z,p);return
        op,xs=node
        if (op=='series')!=p:
            for k,x in enumerate(xs):
                mid=z
                if k<len(xs)-1:
                    mid=f'j{len(nodes)}';nodes.append(mid)
                make(x,y,mid,p);y=mid
        else:
            for x in xs:make(x,y,z,p)
    for key in 'ABCD'[:n]:
        if 'n'+key in str(net):
            mos('n'+key,key,'0',False);mos('n'+key,key,'dd',True);nodes.append('n'+key)
    make(net,'out','0',False);make(net,'out','dd',True)
    lines+=devices+[f'C{k} {node} 0 2f' for k,node in enumerate(nodes)]
    lines += [f'Cload out 0 {load}f','.control','set wr_singlescale','set wr_vecnames','set numdgt=10',f'tran 5p {1000+3000*len(gray)}p 0 5p','wrdata wave.txt v(out) '+' '.join(f'v({x})' for x in 'ABCD'[:n]),'quit','.endc','.end']
    return '\n'.join(lines)+'\n',gray,len(devices)
def run(pair):
    i,load=pair
    name,title,eq,n,net,oracle=cells[i]
    src,gray,count=deck(i,load)
    path=Path('cells')/name.lower()/str(load);path.mkdir(parents=True,exist_ok=True)
    assert (path/'cell.cir').read_bytes()==src.encode(), path
    raw=path/'wave.txt';raw.unlink(missing_ok=True)
    proc=subprocess.run([exe,'-n','-b','cell.cir'],cwd=path,env=env,capture_output=True,timeout=40)
    log=(proc.stdout+proc.stderr).decode(errors='replace')
    (path/'sim.log').write_bytes(log.encode())
    assert not proc.returncode and raw.exists() and not any(x in log.lower() for x in ['error','aborted','timestep too small']),log[-200:]
    rows=[list(map(float,r.split())) for r in raw.read_text().splitlines()[1:] if r.strip()]
    ts=[r[0]*1e12 for r in rows]
    assert all(b>a for a,b in zip(ts,ts[1:])) and all(math.isfinite(v) for r in rows for v in r)
    def sample(t,col=1):
        k=bisect.bisect_left(ts,t)
        return rows[k-1][col]+(rows[k][col]-rows[k-1][col])*(t-ts[k-1])/(ts[k]-ts[k-1])
    def gold(bits):return int(oracle(*map(int,bits)))
    def cross(t,col,up):
        for k in range(bisect.bisect_left(ts,t),bisect.bisect_left(ts,t+2600)):
            a,b=rows[k-1][col],rows[k][col]
            if (a<.9<=b if up else a>.9>=b):return ts[k-1]+(.9-a)*(ts[k]-ts[k-1])/(b-a)
        raise ValueError((name,t,col))
    data=[]
    assert len(set(gray))==2**n
    for j,b in enumerate(gray):
        t=1000+3000*j;old=gray[j-1];q=gold(b);prev=gold(old)
        change=[k for k in range(n) if old[k]!=b[k]]
        assert len(change)==1
        k=change[0]
        assert all(abs(sample(t+2700,2+m)-int(bit)*1.8)<.001 for m,bit in enumerate(b))
        for dt,target in [(-50,prev),(2500,q),(2700,q),(2900,q)]:
            assert abs(sample(t+dt)-1.8*target)<.09,(name,load,b,dt,sample(t+dt))
        delay=None
        if q!=prev:
            delay=cross(t,1,q)-cross(t,2+k,int(b[k]))
            assert 0<delay<2200,(name,b,delay)
        data.append(dict(bits=b,old=old,y=q,delay=round(delay,2) if delay else None,volts=round(sample(t+2700),5),trace=[round(sample(t+x),5) for x in range(-100,2701,10)]))
    with (path/'checks.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['from','to','expected','measured_V','delay_ps'])
        for r in data:w.writerow([r['old'],r['bits'],r['y'],r['volts'],r['delay']])
    return dict(load=load,source=src,rows=data,count=count,samples=len(rows))
with ThreadPoolExecutor(4) as pool:runs=list(pool.map(run,[(i,k) for i in range(10) for k in [8,32,80]]))
labs=[]
for i,(name,title,eq,n,net,oracle) in enumerate(cells):
    cases=runs[i*3:i*3+3]
    for group in zip(*(case['rows'] for case in cases)):
        a,b,c=[row['delay'] for row in group]
        if a is not None:assert a<b<c,(name,a,b,c)
    assert {r['y'] for r in cases[0]['rows'] if r['delay']}=={0,1}
    print('PASS',name,len(cases)*2**n,'truth rows',sum(bool(r['delay']) for case in cases for r in case['rows']),'delay checks')
    labs.append(dict(name=name,title=title,eq=eq,n=n,cases=cases))
Path('data.json').write_text(json.dumps(labs,separators=(',',':')))
print('PASS',len(runs),'decks',sum(len(c['rows']) for c in runs),'states',sum(bool(r['delay']) for c in runs for r in c['rows']),'delays',sum(c['samples'] for c in runs),'time points')
