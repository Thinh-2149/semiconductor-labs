"""Power control RTL and independent reference checks."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import sys,random,json,subprocess,csv
root=Path(__file__).resolve().parent
spec=[
('soft-ramp','Khởi động mềm','Bước tăng',[3,7,13],'Mức đặt','Giới hạn','Đạt đích','EN bật cho phép tăng từng bước tới 180. Tắt EN xóa mức đặt.','Bậc cuối'),
('rail-slew','Bám điện áp','Bước tối đa',[4,10,20],'Mức ra','Đích','Đã bám','Đầu ra tiến gần yêu cầu theo cả hai chiều. Mỗi nhịp chỉ được đổi tối đa một bước.','Đổi chiều'),
('nonoverlap','Khoảng chết','Nhịp trống',[1,2,4],'Gate H','Gate L','Cả hai tắt','Mỗi lần đổi lệnh, cả hai gate tắt đủ số nhịp đã chọn. Lệnh mới trong khoảng trống khởi động lại bộ đếm.','Đảo lệnh'),
('phase-bank','Bốn pha lệch nhau','Độ rộng',[2,4,7],'Mặt nạ','Pha','Chồng pha','Bốn kênh bật cách nhau 4 nhịp trong chu kỳ 16. Cờ báo khi nhiều kênh cùng bật.','Pha tiếp'),
('density-mod','Điều chế mật độ','Mã đặt',[40,104,200],'Xung','Phần dư','Tràn','Bộ tích lũy 8 bit phát một xung khi tràn. Đếm xung để thấy tỉ lệ mã đặt trên 256.','Xung tiếp'),
('skip-reg','Bỏ xung theo tải','Ngưỡng dưới',[65,95,125],'Phát xung','Cho phép','Vừa khóa','Mở chuỗi xung dưới ngưỡng thấp, ngừng ở ngưỡng cao hơn 24 mã. Phản hồi là tín hiệu thử định sẵn.','Vừa khóa'),
('bor-release','Giữ reset khi sụt áp','Nhịp ổn định',[2,4,8],'Reset','Liên tiếp','Nhả reset','Sụt dưới mã 150 sẽ giữ reset tại cạnh clock kế tiếp. Cần đủ nhịp tốt liên tục để nhả.','Lần nhả'),
('rail-order','Trình tự cấp nguồn','Thời gian chờ',[2,5,9],'Mặt nạ','Bộ đếm','Đủ nguồn','Bật lần lượt ba đường nguồn. Mỗi bước cần tín hiệu nguồn tốt liên tục, mất tín hiệu sẽ tắt cả ba.','Bật tầng'),
('energy-trip','Tích lũy quá dòng','Mức ngắt',[80,140,220],'Tích lũy','I²','Ngắt','Cộng bình phương mã dòng rồi trừ 9 mỗi nhịp. Chặn dưới 0, bão hòa ở 255. Lỗi giữ đến lệnh xóa.','Chạm ngưỡng'),
('hiccup-retry','Thử cấp lại','Thời gian nghỉ',[3,6,10],'Cho cấp','Còn nghỉ','Thử lại','Khi mã dòng vượt 180, nghỉ đủ số nhịp rồi thử cấp lại một nhịp. Nếu lỗi còn, chu kỳ lặp lại.','Thử tiếp')]
logic=[
("""wire [9:0] sum=y+cfg;""","""aux<=180; y<=!x ? 0 : sum>=180 ? 180 : sum;
flag<=x!=0 && sum>=180;"""),
("""wire [9:0] up=y+cfg;
wire [9:0] down=x+cfg;""","""aux<=x; flag<=up>=x && down>=y;
if(up<x) y<=up; else if(down<y) y<=y-cfg; else y<=x;"""),
("reg last; reg [7:0] wait_n;","""last<=x[0];
if(x[0]!=last) begin wait_n<=cfg-1; y<=0; aux<=0; flag<=1; end
else if(wait_n!=0) begin wait_n<=wait_n-1; y<=0; aux<=0; flag<=1; end
else begin y<=x[0]; aux<=!x[0]; flag<=0; end"""),
("""reg [3:0] p;
wire [3:0] a=p-4,b=p-8,c=p-12;
wire [3:0] gates={c<cfg,b<cfg,a<cfg,p<cfg};""","""p<=p+1; y<=gates; aux<=p; flag<=|(gates & (gates-1));"""),
("wire [8:0] acc=aux[7:0]+cfg;","""aux<=acc[7:0]; y<=acc[8]; flag<=acc[8];"""),
("""reg phase;
wire permit=x<cfg ? 1'b1 : x>=cfg+24 ? 1'b0 : aux[0];""","""phase<=!phase; y<=permit && !phase; flag<=aux[0] && !permit; aux<=permit;"""),
("","""if(x<150) begin aux<=0; y<=1; flag<=0; end
else begin if(aux<cfg) aux<=aux+1; y<=aux+1<cfg; flag<=aux==cfg-1; end"""),
("","""if(!x) begin y<=0; aux<=0; flag<=0; end
else if(y==0) begin y<=1; aux<=0; end
else if(y!=7) begin
 if(aux==cfg-1) begin aux<=0; y<=(y<<1)|1; flag<=y==3; end
 else aux<=aux+1;
end"""),
("""wire [15:0] sq=x*x;
wire [16:0] total=y+sq;
wire [7:0] next_e=total<=9 ? 0 : total>=264 ? 255 : total-9;""","""aux<=sq;
if(clear) begin y<=0; flag<=0; end
else begin y<=next_e; flag<=flag || next_e>=cfg; end"""),
("","""flag<=0;
if(aux!=0) begin aux<=aux-1; y<=0; end
else if(!y) begin y<=1; flag<=1; end
else if(x>180) begin aux<=cfg-1; y<=0; end""")]
def module(i):
    regs,body=logic[i]
    extra={2:'last<=0; wait_n<=0;',3:'p<=0;',5:'phase<=0;'}.get(i,'')
    return f"""module power_{i}(input wire clk,rst,clear,input wire [7:0] x,cfg,
  output reg [15:0] y,aux, output reg flag);
  {regs}
  always @(posedge clk) begin
    if(rst) begin y<={int(i in (6,9))}; aux<=0; flag<=0; {extra} end
    else begin
      {body.replace(chr(10),chr(10)+'      ')}
    end
  end
endmodule
"""
def oracle(i,c,seq):
    y=int(i in (6,9));u=f=0;last=0;event=-100;good=0
    for n,(x,clear) in enumerate(seq):
        if i==0:y=min(180,y+c) if x else 0;u=180;f=y==180
        if i==1:y+=max(-c,min(c,x-y));u=x;f=x==y
        if i==2:
            if last!=x%2:event=n
            last=x%2;f=n-event<c;y=last*(not f);u=(1-last)*(not f)
        if i==3:
            on=[k for k in range(4) if (n-4*k)%16<c]
            y=sum(2**k for k in on);u=n%16;f=len(on)>1
        if i==4:y=(n+1)*c//256-n*c//256;u=(n+1)*c%256;f=y
        if i==5:
            prev=u;u=int(x<c or (u and x<c+24));y=u*(1-n%2);f=prev and not u
        if i in (6,7):
            good=good+1 if x>=(150 if i==6 else 1) else 0
            if i==6:u=min(c,good);y=good<c;f=good==c
            else:
                y=0 if not good else (1<<min(3,1+(good-1)//c))-1
                u=(good-1)%c if good and y<7 else 0;f=y==7
        if i==8:
            u=x*x;y=0 if clear else min(255,max(0,y+u-9));f=(not clear) and (f or y>=c)
        if i==9:
            if n>event+c and x>180:event=n
            y=n>=event+c;u=max(event+c-n-1,0);f=n==event+c
        yield [int(y),int(u),int(f)]
def inputs(i,n):
    v=[int(4<=n<70),[16,205,45,153][n//24],(n//12)%2 if n!=26 else 1,0,0,40+abs(n%36-18)*7,80 if n in (0,4,5,32,65) else 200,int(n not in (0,40,75)),6 if 12<=n<29 or 64<=n<83 else 2,215 if 10<=n<42 or 60<=n<78 else 35][i]
    return [v,int(i==8 and n in (48,90))]
tb="""`timescale 1ns/1ps
module tb;
 reg clk=0,rst,clear;
 reg [7:0] x,cfg;
 wire [15:0] y,aux;
 wire flag;
 integer fd,fo,k,rc,ey,eu,ef;
 power_ID dut(.*);
 initial begin
   fd=$fopen("vectors.txt","r"); fo=$fopen("actual.csv","w");
   $dumpfile("wave.vcd"); $dumpvars(0,tb);
   $fdisplay(fo,"cycle,x,cfg,clear,rst,y,aux,flag");
   for(k=0;k<TOTAL;k=k+1) begin
     rc=$fscanf(fd,"%d %d %d %d %d %d %d",x,cfg,clear,rst,ey,eu,ef);
     if(rc!=7)$fatal(1,"input");
     #5 clk=1; #1;
     if(y!==ey[15:0] || aux!==eu[15:0] || flag!==ef[0]) $fatal(1,"cycle %d actual %d %d %d expected %d %d %d",k,y,aux,flag,ey,eu,ef);
     $fdisplay(fo,"%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d",k,x,cfg,clear,rst,y,aux,flag);
     #4 clk=0;
   end
   $display("PASS TOTAL cycles"); $finish;
 end
endmodule
"""
def run(i):
    slug,title,control,configs,y,u,flag,note,jump=spec[i]
    folder=root/'day19'/slug;folder.mkdir(exist_ok=True,parents=True)
    def write(name,s):(folder/name).write_bytes(s.encode())
    seq=[];rng=random.Random(1900+i);cases=[]
    for c in configs:
        for test in range(2):
            seq.append([0,c,0,1,int(i in (6,9)),0,0])
            stimuli=[inputs(i,n) for n in range(96)] if not test else [[rng.choice([0,255,150,149,180,181,rng.randrange(256)]),int(n%53==0)] for n in range(320)]
            if not test:cases.append(dict(k=c,start=len(seq)))
            for (x,clr),a in zip(stimuli,oracle(i,c,stimuli)):seq.append([x,c,clr,0,*a])
    assert (folder/'rtl.sv').read_bytes()==module(i).encode() and (folder/'tb.sv').read_bytes()==tb.replace('_ID','_'+str(i)).replace('TOTAL',str(len(seq))).encode()
    write('vectors.txt',''.join(' '.join(map(str,s))+'\n' for s in seq))
    def call(args):return subprocess.check_output(args,cwd=folder,text=True,stderr=subprocess.STDOUT)
    call(['iverilog','-g2012','-s','tb','-o','sim.vvp','rtl.sv','tb.sv'])
    log=call(['vvp','sim.vvp'])
    report=call(['yosys','-p',f'read_verilog -sv rtl.sv; synth -top power_{i} -noabc; check -assert; stat'])
    write('sim.log',log);write('synth.log',report)
    (folder/'sim.vvp').unlink(missing_ok=True)
    assert 'PASS 1254 cycles' in log and 'Found and reported 0 problems' in report
    rows=[list(map(int,r)) for r in list(csv.reader((folder/'actual.csv').read_text().splitlines()))[1:]]
    assert rows==[[j]+s for j,s in enumerate(seq)]
    for c in cases:c['rows']=[[n,r[1],r[5],r[6],r[7]] for n,r in enumerate(rows[c['start']:c['start']+96])]
    write('README.md',f'# {title}\n\n{note}\n\n{control} = {configs}. Outputs y, aux, flag = {y}, {u}, {flag}. Synchronous reset, stable cfg per run. Inputs x, cfg, clear, rst precede three expected outputs in vectors.txt. Run iverilog -g2012 -s tb -o sim.vvp rtl.sv tb.sv then vvp sim.vvp.\n')
    print('PASS',slug,len(rows),flush=True)
    return dict(i=i+10,title=title,slug=slug,control=control,note=note,labels=['Nhịp','Vào',y,u,flag],jump=jump,cases=cases,source=module(i))
if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    with ThreadPoolExecutor(3) as pool:labs=list(pool.map(run,range(10)))
    (root/'day19/data.json').write_text(json.dumps(labs,ensure_ascii=False),encoding='utf8')
