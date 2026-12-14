"""Run ngspice decks, verify physical invariants and record data for the demos."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import csv
import json
import math
import os
import subprocess
import shutil

from studies import METHODS, netlist

ROOT=Path(__file__).resolve().parent
REVIEW=Path(os.environ.get('DAY11_OUTPUT',ROOT/'review')).resolve()
BIN=ROOT/'ucrt64/bin'
SUPPORT=ROOT.parent/'day08/ucrt64/bin'
ENV=dict(os.environ,PATH=os.pathsep.join((str(BIN),str(SUPPORT),os.environ['PATH'])))
LOCAL_WINDOWS=os.name=='nt' and (BIN/'ngspice_con.exe').is_file()
SPICE=os.environ.get('NGSPICE',str(BIN/'ngspice_con.exe') if LOCAL_WINDOWS else (shutil.which('ngspice') or 'ngspice'))
if LOCAL_WINDOWS and 'NGSPICE' not in os.environ:
    startup=ROOT/'startup'
    startup.mkdir(exist_ok=True)
    (startup/'spinit').write_text("* Native devices only\nset num_threads=1\n",encoding='ascii')
    ENV['SPICE_SCRIPTS']=startup.as_posix()

def write(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(data,encoding='utf-8',newline='\n')

def interpolate(x,x0,x1,y0,y1):
    return y0+(y1-y0)*(x-x0)/(x1-x0)

def slope(rows,i,col):
    if i==0: a,b=rows[:2]
    elif i==len(rows)-1: a,b=rows[-2:]
    else: a,b=rows[i-1],rows[i+1]
    return (b[col]-a[col])/(b[0]-a[0])

def trap(rows,values):
    return sum((x[0]-y[0])*(a+b)*.5 for x,y,a,b in zip(rows[1:],rows,values[1:],values))

def through(x,rows,column=1):
    for a,b in zip(rows,rows[1:]):
        if a[0]<=x<=b[0]: return interpolate(x,a[0],b[0],a[column],b[column])
    raise ValueError(x)

def edges(rows,col,level):
    result=[]
    for a,b in zip(rows,rows[1:]):
        va,vb=a[col],b[col]
        if va<level<=vb or vb<=level<va:
            result.append((interpolate(level,va,vb,a[0],b[0]),1 if va<vb else -1))
    return result

def coeff(xs,ys):
    mu=sum(xs)/len(xs)
    ym=sum(ys)/len(ys)
    b=sum((x-mu)*(y-ym) for x,y in zip(xs,ys))/sum((x-mu)**2 for x in xs)
    return b,ym-b*mu

def analyse(index,value,raw):
    if index==0:
        curve=[[x,math.sqrt(max(0,i)*1e6)] for x,i in raw]
        region=[p for p in curve if .72-1e-9<=p[0]<=1.10+1e-9]
        a,b=coeff(*zip(*region))
        vt=-b/a
        assert .545<vt<.555 and a>0,vt
        assert max(abs(a*x+b-y) for x,y in region)<.002
        return curve,{'VTH fit (V)':vt,'Hệ số fit':a,'Sai lệch VTH (mV)':1000*(vt-.55)}
    if index==1:
        knee=value-.55
        conductance=slope(raw,len(raw)-2,1)
        expected=160e-6*(value-.55)**2*.045
        assert conductance>0 and abs(conductance/expected-1)<.02,(conductance,expected)
        assert raw[-1][1]>raw[3][1]>0
        return [[x,i*1e6] for x,i in raw],{'VDS điểm gối (V)':knee,'ro vùng bão hòa (kΩ)':1/conductance/1000,'ID ở 1,8 V (µA)':raw[-1][1]*1e6}
    if index==2:
        expected=.55+.48*(math.sqrt(.7+value)-math.sqrt(.7))
        fit=[(x,math.sqrt(max(0,y))) for x,y in raw if expected+.1<x<expected+.4]
        a,b=coeff(*zip(*fit))
        assert abs(-b/a-expected)<.003 and a>0
        return [[x,y*1e6] for x,y in raw],{'VTH fit (V)':-b/a,'VTH dự báo (V)':expected,'ID tại 1,2 V (µA)':through(1.2,raw)*1e6}
    if index==3:
        curve=[[x,slope(raw,i,1)/y,y*1e6] for i,(x,y) in enumerate(raw) if x>=.65 and y>1e-7]
        gm_id=through(1,curve)
        assert abs(gm_id-2/(1-.55))<.04,gm_id
        assert abs(through(1,raw)/value - .5*160e-6*(1-.55)**2*(1+.045*1.4))<2e-9
        return curve,{'gm/ID tại 1 V (V⁻¹)':gm_id,'ID tại 1 V (µA)':through(1,raw)*1e6,'W (µm)':value}
    if index==4:
        rows=[[x*1e3,slope(raw,i,1),y] for i,(x,y) in enumerate(raw)]
        rd=through(10,rows)
        expected=value+1.2*.025865/0.01
        assert abs(rd-expected)<.02,(rd,expected)
        assert through(1,rows)>rd>through(15,rows)
        return rows,{'r tại 10 mA (Ω)':rd,'r theo công thức (Ω)':expected,'VD tại 10 mA (V)':through(10,rows,2)}
    if index==5:
        current=[-i for _,i,_ in raw]
        reverse=[max(0,-i) if t>=20e-9 else 0 for (t,_,_),i in zip(raw,current)]
        charge=trap(raw,reverse)*1e12
        assert current[0]>1e-3 and abs(current[-1])<1e-6 and max(reverse)>0,(value,current[0],current[-1])
        return [[t*1e9,i*1e3,v] for (t,_,v),i in zip(raw,current)],{'Điện tích ngược (pC)':charge,'Đỉnh dòng ngược (mA)':max(reverse)*1e3,'Dòng thuận đầu (mA)':current[0]*1e3}
    if index==6:
        gradients=[[r[0],slope(raw,i,1)] for i,r in enumerate(raw)]
        cross=edges(gradients,1,-1)
        assert len(cross)==2,cross
        vil,vih=(cross[0][0],cross[1][0])
        vl=raw[-1][1]
        vh=raw[0][1]
        assert 0<vil<vih<value and vl<.02 and abs(vh-value)<.02
        return raw,{'VIL (V)':vil,'VIH (V)':vih,'NM thấp (V)':vil-vl,'NM cao (V)':vh-vih}
    timings=[]
    input_edges=edges(raw,1,.9)
    output_edges=edges(raw,2,.9)
    for (t,direction),(v,out_dir) in zip(input_edges,output_edges,strict=True):
        assert direction==-out_dir and v>t,(t,v)
        timings.append((v-t)*1e12)
    assert len(timings)==2,timings
    if index==7:
        accumulated=0
        curve=[[raw[0][0]*1e9,0.0]]
        for a,b in zip(raw,raw[1:]):
            accumulated+=1.8*(b[0]-a[0])*(a[3]+b[3])/2*1e15
            curve.append([b[0]*1e9,accumulated])
        ideal=value*1.8**2
        assert accumulated>0 and abs(accumulated/ideal-1)<.30,(ideal,accumulated)
        return curve,{'Năng lượng nguồn (fJ)':accumulated,'CL·VDD² (fJ)':ideal,'Chênh so với CL·VDD² (%)':(accumulated/ideal-1)*100}
    if index==8:
        overlap=[max(0,min(a,b)) for _,_,_,a,b in raw]
        energy=1.8*trap(raw,overlap)*1e15
        assert energy>0 and max(overlap)>0
        return [[r[0]*1e9,i*1e6,r[1]] for r,i in zip(raw,overlap)],{'Năng lượng chồng dẫn (fJ)':energy,'Đỉnh chồng dẫn (µA)':max(overlap)*1e6}
    assert all(0<t<1000 for t in timings),timings
    return [[p[0]*1e9,p[2],p[1]] for p in raw],{'tPHL (ps)':timings[0],'tPLH (ps)':timings[1],'Trung bình (ps)':sum(timings)/2}

def scenario(index,case,study,value):
    folder=REVIEW/'studies'/study.slug/f'case-{case+1}'
    folder.mkdir(parents=True,exist_ok=True)
    deck=netlist(index,value)
    write(folder/'circuit.cir',deck)
    done=subprocess.run([SPICE,'-n','-b','circuit.cir'],cwd=folder,env=ENV,text=True,encoding='utf-8',
                        errors='replace',capture_output=True,timeout=25)
    out=done.stdout+done.stderr
    write(folder/'simulation.log',out)
    assert done.returncode==0 and 'Error' not in out and 'aborted' not in out,(study.slug,value,out)
    lines=(folder/'trace.txt').read_text().splitlines()
    data=[[float(v) for v in line.split()] for line in lines[1:] if line.strip()]
    assert len(data)>100 and all(math.isfinite(x) for row in data for x in row)
    assert all(a[0]<=b[0] for a,b in zip(data,data[1:]))
    curve,metrics=analyse(index,value,data)
    with (folder/'derived.csv').open('w',encoding='utf-8',newline='') as stream:
        writer=csv.writer(stream)
        writer.writerow([study.xaxis,study.yaxis]+(['VIN (V)' if index in (8,9) else 'V phụ' if index==5 else 'ID (µA)' if index==3 else 'VD (V)'] if len(curve[0])>2 else []))
        writer.writerows(curve)
    if len(curve)>430:
        stride=max(1,len(curve)//410)
        sampled=sorted({*range(0,len(curve),stride),len(curve)-1,
                        min(range(len(curve)),key=lambda i:curve[i][1]),max(range(len(curve)),key=lambda i:curve[i][1])})
        view=[curve[i] for i in sampled]
    else:
        view=curve
    return dict(value=value,label=f'{value:g} {study.units}',points=len(data),curve=[[round(n,7) for n in row] for row in view],
                metrics={k:round(v,6) for k,v in metrics.items()},deck=deck)

def process(pair):
    index,study=pair
    variants=[scenario(index,i,study,v) for i,v in enumerate(study.values)]
    key={2:'VTH fit (V)',3:'ID tại 1 V (µA)',4:'r tại 10 mA (Ω)',5:'Điện tích ngược (pC)',
         6:'NM thấp (V)',7:'Năng lượng nguồn (fJ)',8:'Năng lượng chồng dẫn (fJ)'}.get(index)
    if key:
        y=[v['metrics'][key] for v in variants]
        assert all(a<b for a,b in zip(y,y[1:])),(study.slug,y)
    if index==9:
        y=[c['metrics']['Trung bình (ps)'] for c in variants]
        assert max(y)-min(y)>1,(study.slug,y)
    d=dict(design=index,slug=study.slug,title=study.title,group=study.group,control=study.control,
           note=study.note,xaxis=study.xaxis,yaxis=study.yaxis,variants=variants)
    write(REVIEW/'studies'/study.slug/'result.json',json.dumps(d,ensure_ascii=False,indent=2))
    print(study.slug,len(variants),sum(x['points'] for x in variants),'PASS',flush=True)
    return d

if __name__=='__main__':
    with ThreadPoolExecutor(max_workers=4) as executor:
        reps=list(executor.map(process,enumerate(METHODS)))
    write(REVIEW/'manifest.json',json.dumps(reps,ensure_ascii=False))
    print('TOTAL',sum(len(d['variants']) for d in reps),sum(v['points'] for d in reps for v in d['variants']))
