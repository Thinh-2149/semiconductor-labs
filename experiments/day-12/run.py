"""Run logged ngspice trials and verify transfer, timing and SAR invariants."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import csv
import json
import math
import os
import shutil
import subprocess

from models import STUDIES,build

ROOT=Path(__file__).resolve().parent
OUT=Path(os.environ.get('DAY12_OUTPUT',ROOT/'review')).resolve()
BIN=ROOT.parent/'day11/ucrt64/bin'
RUNTIME=ROOT.parent/'day08/ucrt64/bin'
LOCAL=(BIN/'ngspice_con.exe').is_file()
SPICE=os.environ.get('NGSPICE',str(BIN/'ngspice_con.exe') if LOCAL else (shutil.which('ngspice') or 'ngspice'))
ENV=dict(os.environ,PATH=os.pathsep.join((str(BIN),str(RUNTIME),os.environ['PATH'])))
if LOCAL:
    ENV['SPICE_SCRIPTS']=(ROOT.parent/'day11/startup').as_posix()

def write(path,body):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(body,encoding='utf-8',newline='\n')

def between(value,a,b,c,d):
    return c+(d-c)*(value-a)/(b-a)

def at(rows,x,column=1):
    if x<=rows[0][0]:return rows[0][column]
    for a,b in zip(rows,rows[1:]):
        if a[0]<=x<=b[0] and b[0]!=a[0]:
            return between(x,a[0],b[0],a[column],b[column])
    raise ValueError(x)

def crossings(rows,level,column=1):
    return [(between(level,a[column],b[column],a[0],b[0]),b[column]>a[column]) for a,b in zip(rows,rows[1:])
            if a[column]<level<=b[column] or b[column]<=level<a[column]]

def sar(i,value,raw):
    def trial(v,compensation=0):
        code,analog=0,0
        rows=[]
        gain=at(raw,(1+value)*1e-9) if i==3 else 1
        offset=crossings(raw,.5)[0][0] if i==4 else 0
        for step,bit in enumerate(range(5,-1,-1),1):
            target=code|(1<<bit)
            analog+=(target/64-analog)*gain
            held=v*at(raw,step*4e-9) if i==5 else v
            accept=int(held>=analog+offset-compensation)
            if accept:code=target
            rows.append([bit,target,analog,held,accept,code])
        return code,rows
    check=[]
    replay=[]
    for i2 in range(128):
        v=(i2+.5)/128
        ideal=int(v*64)
        code,steps=trial(v)
        assert 0<=code<=63 and len(steps)==6
        assert sum((1<<step[0]) for step in steps if step[4])==code
        row=[v,code,ideal,code-ideal]
        if i==4:
            compensated,_=trial(v,crossings(raw,.5)[0][0])
            assert compensated==ideal
            row.append(compensated)
        check.append(row)
        replay.append(steps)
    errors=[p[3] for p in check]
    worst=max(map(abs,errors))
    mean=sum(errors)/len(errors)
    if i==4:
        assert abs(crossings(raw,.5)[0][0]-value/1000)<1e-5
        if value==0:assert worst==0
        else:assert mean*value<0
    if i==3:
        assert abs(at(raw,(1+value)*1e-9)-(1-math.exp(-value/3)))<.005
    if i==5:
        assert abs(at(raw,24e-9)-math.exp(-24/(2*value)))<1e-4 and all(e<=0 for e in errors)
    return check,{'Sai số lớn nhất (LSB)':worst,'Sai số trung bình (LSB)':mean,'Mẫu sai mã':sum(bool(e) for e in errors)},replay

def analyse(i,value,raw):
    if i==0:
        expected=lambda code: code/16*value/(value+10)
        assert len(raw)==16 and max(abs(y-expected(x)) for x,y in raw)<2e-6
        return raw,{'Mã 15 (V)':raw[-1][1],'Độ dốc (mV/mã)':1000*raw[-1][1]/15},[]
    if i==1:
        settle=crossings(raw,.99*15/16)[0][0]*1e9-10
        theory=math.log(100)*10*value
        assert abs(settle-theory)<.4 and abs(raw[-1][1]-15/16)<.002
        return [[x*1e9,y] for x,y in raw],{'Xác lập 1% (ns)':settle,'RC dự báo (ns)':theory},[]
    if i==2:
        f=lambda v:max(0,7/16-v,v-8/16)
        area=sum((b[0]-a[0])*1e9*(f(a[1])+f(b[1]))/2 for a,b in zip(raw,raw[1:]))
        excursion=max(map(lambda p:f(p[1]),raw))
        assert abs(raw[0][1]-7/16)<1e-6 and abs(raw[-1][1]-.5)<.002
        assert (area<.001 if value==0 else area>.1)
        return [[t*1e9,y] for t,y in raw],{'Glitch ngoài hai mức (V·ns)':area,'Lệch đỉnh (mV)':excursion*1000},[]
    if 3<=i<=5:
        return sar(i,value,raw)
    if i==6:
        trigger=crossings(raw,.5)
        assert len(trigger)==2
        up,down=[at(raw,t,2) for t,_ in trigger]
        assert abs(up-(.5+value/1000))<.003 and abs(down-(.5-value/1000))<.003
        return [[inp,out,t*1e9] for t,out,inp in raw],{'Ngưỡng quét lên (V)':up,'Ngưỡng quét xuống (V)':down,'Cửa sổ (mV)':(up-down)*1000},[]
    if i==7:
        t=crossings(raw,.8)[0][0]*1e9
        assert 0<t<25 and raw[-1][1]>.9
        return [[t*1e9,v] for t,v in raw],{'Chạm 0,8 V (ns)':t,'VOUT cuối (V)':raw[-1][1]},[]
    if i==8:
        held=at(raw,19e-9)
        assert abs(held-(1-math.exp(-value/2.002)))<.004
        return [[x*1e9,y,c] for x,y,c in raw],{'V giữ (V)':held,'Sai số so với 1 V (mV)':1000*(1-held)},[]
    delta=at(raw,8e-9)-at(raw,18e-9)
    assert abs(delta-value*.0005)<3e-6
    return [[x*1e9,y,c] for x,y,c in raw],{'Sụt áp trong 10 ns (mV)':delta*1000,'Độ dốc lý thuyết (mV/ns)':value*.05},[]

def table(path,header,data):
    with path.open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header)
        w.writerows(data)

def scenario(i,k,s,x):
    path=OUT/'studies'/s.slug/f'case-{k+1}'
    deck=build(i,x)
    write(path/'circuit.cir',deck)
    process=subprocess.run([SPICE,'-n','-b','circuit.cir'],cwd=path,env=ENV,text=True,encoding='utf-8',
                           errors='replace',capture_output=True,timeout=35)
    log=process.stdout+process.stderr
    write(path/'simulation.log',log)
    assert process.returncode==0 and 'Error' not in log and 'aborted' not in log,(s.slug,x,log)
    raw=[[float(v) for v in line.split()] for line in (path/'trace.txt').read_text().splitlines()[1:] if line.strip()]
    assert raw and all(math.isfinite(x) for r in raw for x in r) and all(a[0]<=b[0] for a,b in zip(raw,raw[1:]))
    curve,metrics,steps=analyse(i,x,raw)
    extra={3:['Mã lý tưởng','Sai số LSB'],4:['Mã lý tưởng','Sai số LSB','Mã sau bù'],5:['Mã lý tưởng','Sai số LSB'],
           6:['Thời gian (ns)'],8:['Clock (V)'],9:['Clock (V)']}
    table(path/'derived.csv',[s.xaxis,s.yaxis]+extra.get(i,[]),curve)
    if steps:
        table(path/'sar-steps.csv',['VIN','Bit','Mã thử','DAC (V)','Mẫu giữ (V)','Giữ bit','Mã đã giữ'],
              [[p[0],*step] for p,replay in zip(curve,steps) for step in replay])
    stride=max(1,len(curve)//390)
    indices=sorted({*range(0,len(curve),stride),len(curve)-1,
                    min(range(len(curve)),key=lambda n:curve[n][1]),max(range(len(curve)),key=lambda n:curve[n][1])})
    shown=[[round(n,7) for n in curve[k]] for k in indices]
    return dict(label=f'{x:g} {s.unit}',points=len(raw),deck=deck,curve=shown,
                metrics={k:round(v,6) for k,v in metrics.items()},steps=steps)

def study(i,s):
    cases=[scenario(i,k,s,x) for k,x in enumerate(s.values)]
    k={0:'Mã 15 (V)',1:'Xác lập 1% (ns)',2:'Glitch ngoài hai mức (V·ns)',3:'Sai số lớn nhất (LSB)',
       4:'Sai số trung bình (LSB)',5:'Sai số lớn nhất (LSB)',6:'Cửa sổ (mV)',7:'Chạm 0,8 V (ns)',
       8:'V giữ (V)',9:'Sụt áp trong 10 ns (mV)'}[i]
    vals=[c['metrics'][k] for c in cases]
    if i in (3,4,5,7):
        assert all(a>=b for a,b in zip(vals,vals[1:])) and vals[0]>vals[-1],(s.slug,vals)
    else:
        assert all(a<b for a,b in zip(vals,vals[1:])),(s.slug,vals)
    result=dict(design=i,slug=s.slug,title=s.title,group=s.group,control=s.control,note=s.note,
                xaxis=s.xaxis,yaxis=s.yaxis,variants=cases)
    print(s.slug,len(cases),sum(x['points'] for x in cases),'PASS',flush=True)
    return result

if __name__=='__main__':
    with ThreadPoolExecutor(max_workers=4) as e:
        results=list(e.map(lambda p:study(*p),enumerate(STUDIES)))
    write(OUT/'manifest.json',json.dumps(results,ensure_ascii=False))
    print('TOTAL',sum(len(d['variants']) for d in results),sum(c['points'] for d in results for c in d['variants']),
          sum(len(c['steps'])*6 for d in results for c in d['variants']))
