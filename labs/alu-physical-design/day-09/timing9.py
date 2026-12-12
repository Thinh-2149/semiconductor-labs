"""Cell-area and register-to-register setup study at one fixed Liberty table point."""
from bisect import bisect_right
from collections import Counter
from functools import lru_cache
from hashlib import sha256
import json
import re
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parent
PACK=ROOT/'review' if (ROOT/'review').exists() else ROOT

def write(path, content):
    path.write_text(content,encoding='utf-8',newline='\n')

SLEW=0.020
LOAD=2.0
CELL_MAP={'AND':('AND2_X1',{'A':'A1','B':'A2'}),'OR':('OR2_X1',{'A':'A1','B':'A2'}),
          'XOR':('XOR2_X1',{'A':'A','B':'B'}),'XNOR':('XNOR2_X1',{'A':'A','B':'B'}),
          'NAND':('NAND2_X1',{'A':'A1','B':'A2'}),'NOR':('NOR2_X1',{'A':'A1','B':'A2'}),
          'NOT':('INV_X1',{'A':'A'}),'MUX':('MUX2_X1',{'A':'A','B':'B','S':'S'})}

def groups(text, key):
    pattern=rf'\b{key}\s*\(([^()]*)\)\s*{{'
    for found in re.finditer(pattern,text):
        nesting=1
        for marker in re.finditer(r'[{}]',text[found.end():]):
            nesting+=1 if marker[0]=='{' else -1
            if not nesting:
                yield found[1].strip(),text[found.end():found.end()+marker.start()]
                break

def join_numbers(strs):
    return [[float(x) for x in part.split(',')] for part in strs]

def limits(axis,x):
    assert axis[0] <= x <= axis[-1],(axis,x)
    i=max(0,min(len(axis)-2,bisect_right(axis,x)-1))
    return i,(x-axis[i])/(axis[i+1]-axis[i])

def point(table,x,y):
    xs=join_numbers(re.findall(r'index_1\s*\(\s*"([^"]+)"',table))[0]
    ys=join_numbers(re.findall(r'index_2\s*\(\s*"([^"]+)"',table))[0]
    match=re.search(r'\bvalues\s*\((.*?)\)\s*;',table,re.S)
    grid=join_numbers(re.findall(r'"([^"]+)"',match[1]))
    assert len(grid)==len(xs) and all(len(row)==len(ys) for row in grid)
    i,fx=limits(xs,x)
    j,fy=limits(ys,y)
    bottom=grid[i][j]*(1-fy)+grid[i][j+1]*fy
    top=grid[i+1][j]*(1-fy)+grid[i+1][j+1]*fy
    return bottom*(1-fx)+top*fx

def extract(path):
    data=path.read_bytes()
    provenance_path=ROOT/'liberty-provenance.json'
    if not provenance_path.exists():
        provenance_path=PACK/'asic/liberty-provenance.json'
    provenance=json.loads(provenance_path.read_text())
    assert sha256(data).hexdigest()==provenance['sha256']
    selected={name for name,_ in CELL_MAP.values()}|{'DFF_X1'}
    arcs={}
    areas={}
    for name,cell in groups(data.decode('ascii'),'cell'):
        if name not in selected:
            continue
        areas[name]=float(re.search(r'\barea\s*:\s*([\d.]+)',cell)[1])
        arcs[name]={}
        for pin,section in groups(cell,'pin'):
            for _,timing in groups(section,'timing'):
                related=re.search(r'\brelated_pin\s*:\s*"([^"]+)"',timing)[1]
                sense=re.search(r'\btiming_type\s*:\s*(\w+)',timing)
                sense=sense[1] if sense else 'combinational'
                if sense not in ('combinational','rising_edge','setup_rising'):
                    continue
                tables=('rise_constraint','fall_constraint') if sense=='setup_rising' else ('cell_rise','cell_fall')
                samples=[point(table,SLEW,SLEW if sense=='setup_rising' else LOAD)
                         for key in tables for _,table in groups(timing,key)]
                if samples:
                    lookup=(pin,related,sense)
                    arcs[name][lookup]=max(max(samples),arcs[name].get(lookup,float('-inf')))
    assert selected==areas.keys()
    return areas,arcs,provenance

def evaluate(path,areas,arcs):
    net=json.loads(path.read_text())['modules']['lab']
    cells=net['cells']
    counts=Counter()
    drivers={}
    sinks=[]
    dff=arcs['DFF_X1'][('Q','CK','rising_edge')]
    setup=arcs['DFF_X1'][('D','CK','setup_rising')]
    mux_delay=arcs['MUX2_X1'][('Z','A','combinational')]
    names={bit:f'{name}[{i}]' for name,wire in net['netnames'].items() if not name.startswith('$')
           for i,bit in enumerate(wire['bits'])}
    for cell in cells.values():
        kind=cell['type'][2:-1]
        pins={pin:wires[0] for pin,wires in cell['connections'].items()}
        if kind in ('SDFF_PP0','DFF_P'):
            counts['DFF_X1']+=1
            synced=kind.startswith('SDFF')
            if synced: counts['MUX2_X1']+=1
            sinks.append((pins['Q'],pins['D'],setup+(mux_delay if synced else 0),synced))
            drivers[pins['Q']]=('flop',())
        else:
            cell_type,input_map=CELL_MAP[kind]
            out='Z' if ('Z',next(iter(input_map.values())),'combinational') in arcs[cell_type] else 'ZN'
            fanin=tuple((pins[src],arcs[cell_type][(out,pin,'combinational')]) for src,pin in input_map.items())
            counts[cell_type]+=1
            drivers[pins['Y']]=(cell_type,fanin)

    @lru_cache(None)
    def arrival(bit):
        if bit not in drivers:
            return None
        kind,inputs=drivers[bit]
        if kind=='flop':
            return dff,[names.get(bit,str(bit)),'DFF clock→Q']
        visits=[(arrival(pin),delay) for pin,delay in inputs]
        possible=[(source_time+delay,route+[kind]) for src,delay in visits if src is not None
                  for source_time,route in [src]]
        return max(possible,key=lambda v:v[0]) if possible else None

    paths=[]
    for output,data,tail,synced in sinks:
        before=arrival(data)
        if before is not None:
            delay,route=before
            paths.append((delay+tail,route+(['Reset mux'] if synced else [])+['DFF setup',names.get(output,str(output))]))
    assert paths
    minimum,critical=max(paths,key=lambda pair:pair[0])
    sweep=[round(p/100,2) for p in range(50,151,5)]
    return dict(area=round(sum(areas[k]*c for k,c in counts.items()),3),cells=dict(sorted(counts.items())),
                minimum=round(minimum,5),critical=critical,paths=len(paths),
                sweep=[dict(period=p,slack=round(p-minimum,5)) for p in sweep])

if __name__=='__main__':
    out=PACK/'asic'
    out.mkdir(exist_ok=True)
    library=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'nangate45.lib'
    area,arcs,prov=extract(library)
    labs=PACK/'labs' if (PACK/'labs').exists() else PACK
    models=[evaluate(labs/slug/'netlist.json',area,arcs)
            for slug in ('alu-synthesis-baseline','alu-clock-constraint-sweep','alu-area-timing-tradeoff')]
    assert models[0]==models[1]
    summary=dict(ripple=models[0],lookahead=models[2],source=prov,slewNs=SLEW,loadFf=LOAD)
    write(out/'results.json',json.dumps(summary,ensure_ascii=False,indent=2))
    write(out/'README.md',f"""# ALU 4-bit · Area and setup estimate

- Liberty source: {prov['url']}
- SHA-256: `{prov['sha256']}`.
- Typical Nangate45, 1.10 V, 25 °C. Research library. Area here is sum of the X1 cell areas.
- Technology treatment: each Yosys generic Boolean primitive is translated one-for-one to a corresponding Nangate45 X1 cell. A synchronous reset flop is modeled by one 2-to-1 mux plus a DFF. No ABC remapping is used.
- Compute maximum register-to-register combinational paths at a fixed input slew of {SLEW} ns and fixed output capacitance of {LOAD} fF for every timing arc, using the larger rise/fall value, bilinearly interpolated. Setup lookup uses the same {SLEW} ns for clock and data slew. Add clock-to-Q and setup; synchronous reset is held inactive during normal data timing.
- The sweep subtracts this estimate from each requested clock period. It does not modify the netlist, propagate slew, calculate fanout or wires, estimate hold/IO/clock-tree delays, or place and route the cells. It is an educational pre-layout model, separate from sign-off STA.

| Architecture | Cell area (µm²) | Estimated minimum period (ns) |
|---|---:|---:|
| Ripple carry | {models[0]['area']} | {models[0]['minimum']} |
| Carry lookahead | {models[2]['area']} | {models[2]['minimum']} |

Inspect `results.json` for the path and clock sweep. Reproduce with the pinned Liberty file, the provided netlist JSON and `timing9.py`.
""")
    for name,result in zip(('Ripple','Clock sweep baseline','Lookahead'),models):
        print(name,result['area'],result['minimum'],result['critical'],flush=True)
