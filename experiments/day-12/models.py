"""Day 12 educational mixed-signal experiment definitions."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Study:
    slug: str
    title: str
    group: str
    control: str
    values: tuple
    unit: str
    note: str
    xaxis: str
    yaxis: str

STUDIES=[
 Study('r2r-load-line','R–2R dưới tải','R–2R DAC','R tải',(10,30,100),'kΩ','Gạt các bit của DAC 4 bit và xem tải làm giảm độ dốc điện áp theo mã.','Mã DAC','VOUT (V)'),
 Study('r2r-capacitive-settling','R–2R và thời gian xác lập','R–2R DAC','C tải',(1,3,7),'pF','Bật xung từ mã 0 lên 15 và đo thời gian vào dải 1% giá trị cuối.','Thời gian (ns)','VOUT (V)'),
 Study('r2r-major-carry-glitch','Glitch khi DAC chuyển 0111 → 1000','R–2R DAC','Trễ MSB',(0,1,3),'ns','Tách đường đi của MSB với ba bit thấp rồi xem phần điện áp lệch khỏi hai mức ổn định.','Thời gian (ns)','VOUT (V)'),
 Study('sar-dac-settling-budget','SAR và ngân sách xác lập DAC','SAR ADC · mô hình lai','Thời gian mỗi bit',(2,6,22),'ns','Dùng đáp ứng bước DAC đo từ SPICE trong thuật toán SAR 6 bit bằng Python.','VIN (V)','Mã SAR'),
 Study('sar-comparator-offset-map','Hiệu chuẩn offset cho SAR','SAR ADC · mô hình lai','Offset',(-12,0,12),'mV','Trích ngưỡng comparator từ SPICE, rồi bật hoặc tắt bù ngưỡng trong SAR 6 bit để so mã.','VIN (V)','Mã SAR'),
 Study('sar-hold-droop-budget','SAR đọc mẫu bị droop','SAR ADC · mô hình lai','R rò',(20,80,400),'MΩ','Mẫu vào suy giảm theo đường RC từ SPICE trong lúc Python thử lần lượt sáu bit.','VIN (V)','Mã SAR'),
 Study('comparator-schmitt-window','Vòng hysteresis comparator','Comparator','Nửa độ rộng hysteresis',(20,50,100),'mV','Quét VIN lên và xuống trên mô hình Schmitt dùng công tắc, đọc hai ngưỡng khác nhau.','VIN (V)','VOUT (V)'),
 Study('comparator-overdrive-regeneration','Thời gian tái sinh theo overdrive','Comparator','Overdrive',(1,4,16),'mV','Mô hình khuếch đại tái sinh bằng hồi tiếp dương. Đo thời gian từ lúc bắt đầu đến 0,8 V.','Thời gian (ns)','VOUT (V)'),
 Study('track-hold-acquisition-window','Cửa sổ lấy mẫu track-and-hold','Track & hold','Cửa sổ TRACK',(1,3,8),'ns','Nguồn 1 V nạp tụ qua điện trở khi công tắc bật. Điện áp giữ phụ thuộc thời gian TRACK.','Thời gian (ns)','V giữ (V)'),
 Study('track-hold-leakage-droop','Dốc sụt áp trong pha HOLD','Track & hold','Dòng rò',(10,30,80),'nA','Cùng tụ 20 fF, đổi dòng rò và đối chiếu độ dốc HOLD với I/C.','Thời gian (ns)','V giữ (V)'),
]

def setup(i,value,body,analysis,fields):
    s=STUDIES[i]
    return (f"Day 12 {s.slug} {value} {s.unit}\n{body}\n.options method=gear maxord=2 reltol=1e-5\n"
            f".control\nset wr_singlescale\nset wr_vecnames\n{analysis}\nwrdata trace.txt {fields}\nquit\n.endc\n.end\n")

def ladder(i,value):
    body=[]
    for k in range(4):
        bit=3-k
        if i==0:
            levels=','.join(f'{code},{(code>>bit)&1}' for code in range(16))
            body.append(f'B{k} b{k} 0 V=pwl(v(code),{levels})')
        else:
            pre=(7>>bit)&1 if i==2 else 0
            post=(8>>bit)&1 if i==2 else 1
            delay=10+(value if i==2 and bit==3 else 0)
            body.append(f'V{k} b{k} 0 PWL(0 {pre} {delay}n {pre} {delay+.1}n {post} 500n {post})')
        body.append(f'Rleg{k} n{k} b{k} 20k')
        if k<3:body.append(f'Rpath{k} n{k} n{k+1} 10k')
    body.append('Rterm n3 0 20k')
    if i==0:
        body.extend(['VCODE code 0 0',f'Rload n0 0 {value}k'])
        analysis='dc VCODE 0 15 1'
    else:
        body.append(f'Cload n0 0 {value if i==1 else .05}p')
        analysis='tran .08n 500n 0 .1n' if i==1 else 'tran .01n 19n 0 .02n'
    return setup(i,value,'\n'.join(body),analysis,'v(n0)')

def build(i,value):
    if i<3:
        return ladder(i,value)
    if i==3:
        body='VSTEP in 0 PULSE(0 1 1n .015n .015n 48n 100n)\nR1 in out 3k\nC1 out 0 1p'
        return setup(i,value,body,'tran .03n 30n 0 .04n','v(out)')
    if i==4:
        body=f'VIN in 0 0\nB1 out 0 V=max(0,min(1,0.5+1000*(v(in)-({value/1000}))))\nR1 out 0 1Meg'
        return setup(i,value,body,'dc VIN -.025 .025 .00005','v(out)')
    if i==5:
        return setup(i,value,f'C1 hold 0 2f IC=1\nR1 hold 0 {value}Meg','tran .04n 26n 0 .05n uic','v(hold)')
    if i==6:
        body=(f'VIN in 0 PWL(0 0 30n 1 60n 0)\nVDD supply 0 1\nRP supply out 5k\n'
              f'S1 out 0 in 0 sm\n.model sm SW(Ron=10 Roff=1e10 Vt=.5 Vh={value/1000})')
        return setup(i,value,body,'tran .03n 60n 0 .04n','v(out) v(in)')
    if i==7:
        body=f'VIN in 0 {value/1000}\nBAMP drive 0 V=tanh(14*v(out)+30*v(in))\nR1 drive out 10k\nC1 out 0 1p IC=0'
        return setup(i,value,body,'tran .012n 27n 0 .02n uic','v(out)')
    opening=2+value if i==8 else 5
    leak=0 if i==8 else value
    body=(f"VIN in 0 1\nVCLK clk 0 PWL(0 0 2n 0 2.01n 1 {opening}n 1 {opening+.01}n 0 20n 0)\n"
          f"R1 in a 100k\nS1 a hold clk 0 sm\n.model sm SW(Ron=100 Roff=1e12 Vt=.5 Vh=0)\n"
          f"C1 hold 0 20f IC=0\nI1 hold 0 PWL(0 0 {opening}n 0 {opening+.02}n {leak}n 20n {leak}n)")
    return setup(i,value,body,'tran .015n 20n 0 .025n uic','v(hold) v(clk)')
