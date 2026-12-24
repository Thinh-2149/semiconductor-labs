from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import math,random,sys,subprocess,json
root=Path(__file__).resolve().parent
W,H=64,40
def clip(x):return min(255,max(0,int(x)))
def scene(s,x,y):
    if s==0:
        rgb=(252,180-y*3,119-y)
        if (x-43)**2+(y-13)**2<=91:rgb=(255,246,178)
        if y>21+4*math.cos(x*.22):rgb=(141,79,109)
        if y>25+4*math.sin(x*.27):rgb=(48,47,88)
        if y>=28:rgb=(37,102+y,163) if abs(x-43)>2+(y*7)%10 or y%2 else (255,197,98)
        if x<15 and y>=27-x//4:rgb=(18,32,49)
        if 7<=x<=10 and 13<=y<=25:rgb=(245,231,204) if y%7>=3 else (213,49,41)
        if abs(x-8.5)<=3 and 10<=y<=13:rgb=(28,39,62) if y!=12 or x not in (8,9) else (255,255,140)
    elif s==1:
        rgb=(18,21+y*2,67+y)
        if (x*31+y*17)%83==3:rgb=(237,218,163)
        if (x-17)**2+(y-11)**2<48:rgb=(155,250,235)
        for n in range(8):
            top=8+(n*13)%21
            if x//8==n and x%8<7 and y>=top:
                rgb=(224,95+15*n,55) if x%3==1 and y%4<2 else (42,31,84)
        if y>34:rgb=(244,78,124) if y==36 else (35,21,51)
    else:
        r=math.hypot(x-32,y-20)
        rgb=[(242,61,43),(246,180,56),(15,171,136),(30,70,176),(250,235,212)][(x//8+y//8)%5]
        if r<18:rgb=(254,243,213) if int(math.atan2(y-20,x-32)*10)%2 else (20,21,43)
        if r<5:rgb=(238,52,42)
    return rgb
spec=[
('Darkroom','Black level','Subtract the 38-code pedestal. Values below it clamp to zero.','assign y=e>38 ? e-38 : 0;'),
('Iris','Shading correction','Apply a radial gain map in Q1.7 and saturate highlights. The gain map is supplied externally.','wire [15:0] scaled=e*gain+64;\nassign y=scaled>=32768 ? 255 : scaled[14:7];'),
('Fireflies','Hot-pixel repair','Replace a center more than 48 codes above all four neighbors with their rounded mean.','wire [9:0] sum=b+d+f+h+2;\nassign y=(e>b+48 && e>d+48 && e>f+48 && e>h+48) ? sum[9:2] : e;'),
('Rank five','Median filter','Sort the center and its four axial neighbors. Keep the middle value to suppress impulse noise.', '''reg [7:0] v [0:4];
reg [7:0] tmp;
integer j,k;
always @* begin
  v[0]=b; v[1]=d; v[2]=e; v[3]=f; v[4]=h; tmp=0;
  for(j=0;j<4;j=j+1)
    for(k=0;k<4-j;k=k+1)
      if(v[k]>v[k+1]) begin tmp=v[k]; v[k]=v[k+1]; v[k+1]=tmp; end
end
assign y=v[2];'''),
('Prism','RGB to luma','Mix RGB with integer weights 77, 150 and 29. Add 128 before shifting right by eight.','wire [15:0] mix=d*77+e*150+f*29+128;\nassign y=mix[15:8];'),
('Chroma','Color spread','Measure the difference between the brightest and darkest RGB channels. Gray has zero spread.','wire [7:0] hi=d>e ? d:e, lo=d<e ? d:e;\nassign y=(hi>f ? hi:f)-(lo<f ? lo:f);'),
('Soft focus','Gaussian blur','Smooth a 3 × 3 window with separable weights [1, 2, 1]. Divide by 16 with rounding.','wire [11:0] sum=a+c+g+i+2*(b+d+f+h)+4*e+8;\nassign y=sum[11:4];'),
('Etching','Laplacian sharpen','Add the four-neighbor Laplacian to the center and clip both ends.','wire [10:0] pos=5*e, neg=b+d+f+h;\nassign y=pos<neg ? 0 : pos>neg+255 ? 255 : pos-neg;'),
('Fault lines','Sobel edges','Add absolute horizontal and vertical gradients, then saturate to 255.','''wire [9:0] l=a+2*d+g, r=c+2*f+i, t=a+2*b+c, u=g+2*h+i;
wire [10:0] mag=(l>r ? l-r:r-l)+(t>u ? t-u:u-t);
assign y=mag>255 ? 255 : mag;'''),
('Paper cut','Adaptive threshold','Print white when the center exceeds its local 3 × 3 mean by more than 5 codes.','wire [11:0] sum=a+b+c+d+e+f+g+h+i;\nassign y=9*e>sum+45 ? 255 : 0;')]
def ref(n,p,k):
    a,b,c,d,e,f,g,h,i=p
    cross=[b,d,f,h]
    rgb=[d,e,f]
    if n==0:return clip(e-38)
    if n==1:return clip(e*k/128+.5)
    if n==2:return (sum(cross)+2)//4 if e-max(cross)>48 else e
    if n==3:return sorted(cross+[e])[2]
    if n==4:return (sum(x*y for x,y in zip(rgb,[77,150,29]))+128)//256
    if n==5:return max(rgb)-min(rgb)
    if n==6:return (sum(x*y for x,y in zip(p,[1,2,1,2,4,2,1,2,1]))+8)//16
    if n==7:return clip(e+sum(e-x for x in cross))
    if n==8:return clip(sum(abs(sum(x*y for x,y in zip(p,kernel))) for kernel in [[-1,0,1,-2,0,2,-1,0,1],[-1,-2,-1,0,0,0,1,2,1]]))
    return 255 if e>sum(p)/9+5 else 0
tb="""module tb;
reg [7:0] a,b,c,d,e,f,g,h,i,gain,gold;
wire [7:0] y;
MOD dut(.*);
integer fd,out,n,read_n;
initial begin
  fd=$fopen("vectors.txt","r");
  out=$fopen("actual.txt","w");
  for(n=0;n<TOTAL;n=n+1) begin
    read_n=$fscanf(fd,"%d %d %d %d %d %d %d %d %d %d %d",a,b,c,d,e,f,g,h,i,gain,gold);
    #1;
    if(read_n!=11 || y!==gold) $fatal(1,"vector %d expected %d got %d",n,gold,y);
    $fdisplay(out,"%d",y);
  end
  $display("PASS %d vectors",n);
  $finish;
end
endmodule
"""
def lab(n):
    title,label,desc,body=spec[n]
    slug=label.lower().replace(' ','-')
    name=slug.replace('-','_')
    folder=root/'labs'/slug
    folder.mkdir(parents=True,exist_ok=True)
    rtl=f'module {name}(input wire [7:0] a,b,c,d,e,f,g,h,i,gain, output wire [7:0] y);\n{body}\nendmodule\n'
    def write(fn,s):(folder/fn).write_bytes(s.encode())
    rng=random.Random(210+n)
    vec=[];frames=[]
    def add(p,k):vec.append([*p,k,ref(n,p,k)])
    for s in range(3):
        pix=[];gain=[]
        for y in range(H):
            for x in range(W):
                rgb=scene(s,x,y)
                k=128+int(120*((x-32)**2+(y-20)**2)/1424)
                v=round(sum(rgb)/3)
                if n==0:v=clip(v+38)
                if n==1:v=round(128*v/k)
                if n==2 and rng.random()<.055:v=255
                if n==3 and rng.random()<.14:v=rng.choice([0,255])
                pix.append(rgb if n in (4,5) else v)
                gain.append(k)
        def at(x,y):return pix[max(0,min(y,H-1))*W+max(0,min(x,W-1))]
        for j,v in enumerate(pix):
            p=[0]*3+list(v)+[0]*3 if n in (4,5) else [at(j%W+dx,j//W+dy) for dy in (-1,0,1) for dx in (-1,0,1)]
            add(p,gain[j])
        frames.append(dict(src=bytes(b for v in pix for b in (v if isinstance(v,tuple) else [v])).hex(),gain=gain if n==1 else []))
    for mask in range(512):add([255*((mask>>i)&1) for i in range(9)],255)
    for v in range(256):add([v]*9,128)
    for _ in range(1536):add([rng.randrange(256) for _ in range(9)],rng.randrange(256))
    assert (folder/'rtl.sv').read_bytes()==rtl.encode()
    assert (folder/'tb.sv').read_bytes()==tb.replace('MOD',name).replace('TOTAL',str(len(vec))).encode()
    write('vectors.txt',''.join(' '.join(map(str,row))+'\n' for row in vec))
    def call(cmd):return subprocess.check_output(cmd,cwd=folder,text=True,stderr=subprocess.STDOUT)
    call(['iverilog','-g2012','-s','tb','-o','sim.vvp','rtl.sv','tb.sv'])
    log=call(['vvp','sim.vvp'])
    report=call(['yosys','-p',f'read_verilog -sv rtl.sv; synth -top {name} -noabc; check -assert; stat'])
    write('sim.log',log);write('synth.log',report)
    (folder/'sim.vvp').unlink(missing_ok=True)
    actual=list(map(int,(folder/'actual.txt').read_text().split()))
    assert actual==[r[-1] for r in vec] and 'Found and reported 0 problems' in report
    for s,f in enumerate(frames):f['out']=bytes(actual[s*W*H:(s+1)*W*H]).hex()
    print('PASS',slug,len(vec),'vectors + synthesis',flush=True)
    return dict(title=title,label=label,desc=desc,slug=slug,rtl=rtl,frames=frames)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    with ThreadPoolExecutor(3) as pool:labs=list(pool.map(lab,range(10)))
    (root/'data.json').write_text(json.dumps(labs,separators=(',',':')))
    print('PASS 99840 comparisons, 10 kernels')
