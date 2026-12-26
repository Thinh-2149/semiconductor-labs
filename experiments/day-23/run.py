"""Wafer Sort. Reproduce synthetic stimuli, RTL traces and generic synthesis."""
from pathlib import Path
import sys,json,random,subprocess
from concurrent.futures import ThreadPoolExecutor
root=Path(__file__).resolve().parent
spec=[
('edge_mask','Rim','Radius ×2',[13,15,16],'Center rule','A die is eligible when its center falls inside the circular test area. Distances use half-pitch units.','Distance²','Limit²','Eligible',
'''wire [4:0] dx=x<8 ? 15-2*x : 2*x-15;
wire [4:0] dy=y<8 ? 15-2*y : 2*y-15;
wire [9:0] d=dx*dx+dy*dy;
wire [9:0] lim=cfg*cfg;''','u<=d; v<=lim; flag<=d<=lim;'),
('reticle_map','Step & repeat','Field width',[2,4,8],'Reticle address','Split the die address into a square exposure field and its local slot. Both IDs start at zero. The flag marks the first slot.','Field','Slot','Origin','',
'''case(cfg)
2: begin u<={y[3:1],x[3:1]}; v<={y[0],x[0]}; flag<=!(x[0]|y[0]); end
4: begin u<={y[3:2],x[3:2]}; v<={y[1:0],x[1:0]}; flag<=!(|x[1:0] || |y[1:0]); end
default: begin u<={y[3],x[3]}; v<={y[2:0],x[2:0]}; flag<=!(|x[2:0] || |y[2:0]); end
endcase'''),
('probe_path','Switchback','Route',[0,1,2],'Probe coordinates','Convert the visit index to a serpentine route. Choose horizontal, vertical or mirrored rows. A turn marks the end of a line.','Probe X','Probe Y','Turn',
'wire [3:0] col=y[0] ? ~x : x;', 'u<=cfg==1 ? y : cfg==2 ? (15-col) : col; v<=cfg==1 ? col : y; flag<=x==15;'),
('site_enable','Contact','Active heads',[2,3,4],'Parallel probe mask','Enable the first N adjacent contacts. A head is blocked at the row boundary or when its site is outside the radius. Bit zero is the anchor.','Mask','Count','All on',
'''function valid;
input [4:0] a;
input [3:0] b;
integer dx,dy;
begin dx=a*2-15; dy=b*2-15; valid=(a<16 && dx*dx+dy*dy<=225); end
endfunction
wire [3:0] mask;
genvar k;
generate for(k=0;k<4;k=k+1) begin: head
assign mask[k]=(k<cfg) && valid({1'b0,x}+k,y);
end endgenerate
wire [2:0] count=mask[0]+mask[1]+mask[2]+mask[3];''','u<=mask; v<=count; flag<=count==cfg;'),
('speed_bin','Chutes','Fast limit',[95,110,125],'Speed grading','Synthetic delay in ps. Up to the limit is fast, the next 30 ps is standard. Higher delays fail.','Delay','Bin','Reject','', 'u<=sample; v<=sample<=cfg ? 0 : sample<=cfg+30 ? 1 : 2; flag<=sample>cfg+30;'),
('guard_band','Safe zone','Margin',[2,8,16],'Guard band','Nominal codes are 80 through 160 inclusive. Shrink both sides by the margin and send borderline codes for retest.','Code','Class','Retest',
'wire inside_spec=sample>=80 && sample<=160;\nwire clear_spec=sample>=80+cfg && sample<=160-cfg;', 'u<=sample; v<=clear_spec ? 0 : inside_spec ? 1 : 2; flag<=inside_spec && !clear_spec;'),
('cluster_vote','Hotspot','Min neighbors',[2,4,6],'Cluster detector','Count failed neighbors in an eight-site ring. Only a failing center with enough failing neighbors raises an alert. Map edges are zero padded.','Neighbors','Center fail','Cluster',
'wire [3:0] count=ring[0]+ring[1]+ring[2]+ring[3]+ring[4]+ring[5]+ring[6]+ring[7];','u<=count; v<=bad; flag<=bad && count>=cfg;'),
('row_burst','Fault ribbon','Run length',[2,3,5],'Row streak','Track consecutive failed sites along a row. The streak resets on a good site or a new row. Peak includes the current site.','Streak','Row peak','Burst',
'wire [9:0] streak=!bad ? 0 : x==0 ? 1 : u+1;', 'u<=streak; v<=x==0 || streak>v ? streak : v; flag<=streak>=cfg;'),
('yield_monitor','Balance','Target %',[80,90,95],'Running yield','Count tested and passing sites. Compare 100 × passes with target × total without division. The flag means below target.','Pass','Tested','Low yield',
'wire [9:0] good=u+(!bad);\nwire [9:0] total=v+1;', 'u<=good; v<=total; flag<=good*100<total*cfg;'),
('trip_latch','Stop line','Trip count',[3,5,7],'Fail-stop controller','Latch stop after N consecutive failures across rows. Frozen count and trip address remain until reset. Subsequent samples are ignored.','Streak','Trip ID','Stopped','',
'''if (!flag) begin
  u<=bad ? u+1 : 0;
  if (bad && u+1>=cfg) begin flag<=1; v<={y,x}; end
end''')]
tb="""module tb;
reg clk=0,rst,bad;
reg [7:0] sample,ring,cfg;
reg [3:0] x,y;
wire [9:0] u,v;
wire flag;
integer a,b,c,fd,fo,n,r;
MOD dut(.*);
initial begin
 fd=$fopen("vectors.txt","r"); fo=$fopen("actual.csv","w");
 for(n=0;n<TOTAL;n=n+1) begin
   r=$fscanf(fd,"%d %d %d %d %d %d %d %d %d %d",rst,x,y,sample,bad,ring,cfg,a,b,c);
   #5 clk=1; #1;
   if(r!=10 || u!==a || v!==b || flag!==c) $fatal(1,"Mismatch at %d: %d %d %d expected %d %d %d",n,u,v,flag,a,b,c);
   $fdisplay(fo,"%0d,%0d,%0d,%0d",n,u,v,flag);
   #4 clk=0;
 end
 $display("PASS %d clocks",n); $finish;
end
endmodule
"""
def oracle(i,k,rows):
    fails=[];good=0;count=0;trip=None
    for j,(x,y,s,b,r) in enumerate(rows):
        if i==0:
            dist=round(4*((x-7.5)**2+(y-7.5)**2))
            yield dist,k*k,dist<=k*k
        if i==1:
            yield y//k*(16//k)+x//k,(y%k)*k+x%k,y%k==x%k==0
        if i==2:
            walk=list(range(16))
            if (y%2==1)^(k==2):walk.reverse()
            yield (y if k==1 else walk[x]),(walk[x] if k==1 else y),x==15
        if i==3:
            heads=[m for m in range(k) if x+m<16 and ((x+m-7.5)**2+(y-7.5)**2)**.5<=7.5]
            yield sum(2**m for m in heads),len(heads),len(heads)==k
        if i==4:yield s,int(s>k)+int(s>k+30),s-k>30
        if i==5:
            d=abs(s-120)
            yield s,int(d>40-k)+int(d>40),40-k<d<=40
        if i==6:yield bin(r).count('1'),b,b and bin(r).count('1')>=k
        if i==7:
            if not x:fails=[]
            fails.append(str(b))
            runs=''.join(fails).split('0')
            yield len(runs[-1]),max(map(len,runs)),len(runs[-1])>=k
        if i==8:
            good+=1-b
            yield good,j+1,good*100/(j+1)<k
        if i==9:
            if trip is None:
                count=count+1 if b else 0
                if count==k:trip=j
            yield count,trip or 0,trip is not None
def run(i):
    slug,title,control,configs,kind,desc,l1,l2,l3,wires,body=spec[i]
    folder=root/'labs'/slug;folder.mkdir(parents=True,exist_ok=True)
    def write(n,s):(folder/n).write_bytes(s.encode())
    rtl=f"""module {slug}(input wire clk,rst,bad, input wire [3:0] x,y,
 input wire [7:0] sample,ring,cfg, output reg [9:0] u,v, output reg flag);
{wires}
always @(posedge clk) begin
 if(rst) begin u<=0; v<=0; flag<=0; end
 else begin
  {body}
 end
end
endmodule
"""
    vec=[];cases=[]
    for k in configs:
        rng=random.Random(231)
        for test in range(5):
            vec.append([1,0,0,0,0,0,k,0,0,0])
            bad=[int(rng.random()<.085 or (j%16-9)**2+(j//16-7)**2<=12 or 164<=j<=171) for j in range(256)]
            if test==1:bad=[0]*256
            if test==2:bad=[1]*256
            if test>=3:bad=[rng.randrange(2) for _ in bad]
            def at(x,y):return bad[y*16+x] if 0<=x<16 and 0<=y<16 else 0
            inputs=[]
            for j in range(256):
                x,y=j%16,j//16
                ring=sum(at(x+dx,y+dy)<<m for m,(dx,dy) in enumerate([(-1,-1),(0,-1),(1,-1),(-1,0),(1,0),(-1,1),(0,1),(1,1)]))
                s=rng.randrange(64,179)
                if test:s=j if test<=2 else rng.randrange(256)
                inputs.append([x,y,s,bad[j],j if test in [1,2] else ring])
            if not test:cases.append(dict(k=k,start=len(vec)))
            for row,res in zip(inputs,oracle(i,k,inputs)):vec.append([0,*row,k,*map(int,res)])
    assert len(vec)==3855
    assert (folder/'rtl.sv').read_bytes()==rtl.encode()
    assert (folder/'tb.sv').read_bytes()==tb.replace('MOD',slug).replace('TOTAL',str(len(vec))).encode()
    write('vectors.txt',''.join(' '.join(map(str,r))+'\n' for r in vec))
    def call(cmd):return subprocess.check_output(cmd,cwd=folder,text=True,stderr=subprocess.STDOUT)
    call(['iverilog','-g2012','-s','tb','-o','sim.vvp','rtl.sv','tb.sv'])
    log=call(['vvp','sim.vvp'])
    report=call(['yosys','-p',f'read_verilog -sv rtl.sv; synth -top {slug} -noabc; check -assert; stat'])
    write('sim.log',log);write('synth.log',report)
    (folder/'sim.vvp').unlink(missing_ok=True)
    actual=[list(map(int,s.split(','))) for s in (folder/'actual.csv').read_text().splitlines()]
    assert actual==[[j]+row[-3:] for j,row in enumerate(vec)] and 'Found and reported 0 problems' in report
    for case in cases:
        case['rows']=[vec[j][3:6]+actual[j][1:] for j in range(case['start'],case['start']+256)]
        assert any(r[-1] for r in case['rows'])
    print('PASS',slug,len(vec),'clocks + synthesis',flush=True)
    return dict(slug=slug,title=title,control=control,kind=kind,desc=desc,labels=[l1,l2,l3],cases=cases,rtl=rtl)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    with ThreadPoolExecutor(3) as pool:labs=list(pool.map(run,range(10)))
    (root/'data.json').write_text(json.dumps(labs,separators=(',',':')))
    print('PASS 38550 clocks, 10 kernels')
