from pathlib import Path
import json,os,sys,shutil,random,hashlib,subprocess,tempfile,csv
from concurrent.futures import ThreadPoolExecutor
from design import spec,module,reference
root=Path(__file__).resolve().parent
src=root.parent/'day-16/demo-data.js'
data=src.read_bytes()
assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()=='67493da7c7debd73464bcd38904282d55aebded5'
labs=json.loads(data.decode().split(' = ',1)[1].strip().rstrip(';'))
def nearest(c,x):return min(c['p'],key=lambda p:abs(p[0]-x))[1]
def stim(i,j,c):
    p=c['p'];a=b=0;mark=[]
    def adc(q):return max(0,min(4095,round(q)))
    xs=[p[round(t*(len(p)-1)/95)][1] for t in range(96)]
    if i==0:
        a=[80,160,240][j];x=[adc(v*1800+a+((k*7)%13-6)) for k,v in enumerate(xs)]
    if i==1:x=[adc(v*400) for v in xs]
    if i==2:
        a=adc(nearest(c,65)*4);x=[adc(v*4) for v in xs];x[14:16]=[a-4,a-6];x[-6:]=[a+10]*6
    if i==3:
        x=[adc(v*50) for v in xs];a=x[0];b=x[-1]
    if i==4:
        x=[adc(2048+v*800) for v in xs];mark=[0,32,72]
    if i==5:
        x=[adc(2048+xs[k]*40) for k in list(range(0,96,3))+list(range(95,0,-3))+list(range(0,96,3))]
    if i==6:x=[adc(nearest(c,k*.05)*40) for k in range(96)]
    if i==7:x=[adc(nearest(c,k*.1)*4095/3.3) for k in range(96)]
    if i==8:
        x=[adc(v*4095/3.3) for v in xs];x[20]=0;x[51]=4095;x[79]=0
    if i==9:
        a=int(c['k']*2000);x=[adc(v*25) for v in xs]
    return [[v,a,b,int(k in mark),0] for k,v in enumerate(x)]
tb="""`timescale 1ns/1ps
module tb;
  reg clk=0,rst,mark;
  reg [11:0] x;
  reg [15:0] a,b;
  wire signed [15:0] y,aux;
  wire flag;
  integer fd,logfile,n,ey,ea,ef,k;
  sensor_ID dut(.*);
  initial begin
    fd=$fopen("vectors.txt","r");
    logfile=$fopen("actual.csv","w");
    $dumpfile("waves.vcd"); $dumpvars(0,tb);
    $fdisplay(logfile,"cycle,x,a,b,mark,reset,y,aux,flag");
    for(k=0;k<TOTAL;k=k+1) begin
      n=$fscanf(fd,"%d %d %d %d %d %d %d %d",x,a,b,mark,rst,ey,ea,ef);
      if(n!=8) $fatal(1,"bad input");
      #5 clk=1; #1;
      if(y!==ey[15:0] || aux!==ea[15:0] || flag!==ef[0])
        $fatal(1,"cycle %0d expected %0d %0d %0d got %0d %0d %0d",k,ey,ea,ef,y,aux,flag);
      $fdisplay(logfile,"%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d",k,x,a,b,mark,rst,y,aux,flag);
      #4 clk=0;
    end
    $display("PASS TOTAL cycles"); $finish;
  end
endmodule
"""
def run(i):
    slug,name,group,note,*labels=spec[i]
    folder=root/'labs'/slug;folder.mkdir(parents=True,exist_ok=True)
    def put(file,s):(folder/file).write_bytes(s.encode())
    def read(f):return (folder/f).read_text(encoding='utf8')
    def cmd(args):
        r=subprocess.run(args,cwd=folder,capture_output=True,text=True,timeout=120)
        if r.returncode:raise RuntimeError(slug+str((r.stdout+r.stderr)[-600:]))
        return r.stdout+r.stderr
    seq=[];cases=[]
    for j,c in enumerate(labs[i]['cases']):
        ss=stim(i,j,c);seq.append([0,0,1,0,1]);cases.append(dict(start=len(seq),title=str(c['k'])+' '+labs[i]['unit'],n=len(ss)));seq.extend(ss)
    rng=random.Random(1700+i)
    for k in range(512):
        seq.append([[0,4095,2048,2047,1968,2128,1967,2129][k%8] if k%3==0 else rng.randrange(4096),300,3500,int(k%19==0),int(k%97==0)])
    expected=list(reference(i,seq))
    assert read('rtl.sv')==module(i) and read('tb.sv')==tb.replace('_ID','_'+str(i)).replace('TOTAL',str(len(seq)))
    put('vectors.txt',''.join(' '.join(map(str,row+ans))+'\n' for row,ans in zip(seq,expected)))
    cmd(['iverilog','-g2012','-s','tb','-o','sim.vvp','rtl.sv','tb.sv'])
    log=cmd(['vvp','sim.vvp'])
    report=cmd(['yosys','-p',f'read_verilog -sv rtl.sv; synth -top sensor_{i} -noabc; check -assert; stat'])
    assert 'PASS 803 cycles' in log and 'Found and reported 0 problems' in report
    (folder/'sim.vvp').unlink(missing_ok=True)
    put('sim.log',log);put('synth.log',report)
    rows=[list(map(int,q)) for q in list(csv.reader(read('actual.csv').splitlines()))[1:]]
    assert len(rows)==len(seq) and all(row==[k]+seq[k]+expected[k] for k,row in enumerate(rows))
    for c in cases:c['rows']=[q[1:] for q in rows[c['start']:c['start']+c['n']]]
    print(slug,'PASS',len(rows),'cycles + synthesis',flush=True)
    return dict(i=i,slug=slug,name=name,note=note,group=group,labels=labels,cases=cases,source=module(i),origin=labs[i]['slug'],partner=spec[i^1][0])
if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    with ThreadPoolExecutor(3) as pool:results=list(pool.map(run,range(10)))
    (root/'results.json').write_text(json.dumps(results,ensure_ascii=False,separators=(',',':')),encoding='utf8')
