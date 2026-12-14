"""Parameters and netlists for the ten educational device/CMOS experiments."""
from dataclasses import dataclass

NMOS=".model nmod NMOS (LEVEL=1 VTO=0.55 KP=160u GAMMA=0.48 PHI=0.7 LAMBDA=0.045)"
PMOS=".model pmod PMOS (LEVEL=1 VTO=-0.55 KP=80u GAMMA=0.48 PHI=0.7 LAMBDA=0.055)"

@dataclass(frozen=True)
class Study:
    slug: str
    title: str
    group: str
    control: str
    values: tuple
    units: str
    note: str
    xaxis: str
    yaxis: str

METHODS=[
    Study('mos-threshold-sqrt-fit','Đo VTH từ √ID','MOSFET','VDS',(.9,1.2,1.8),'V',
          'Hồi quy vùng bão hòa từ VGS 0,72–1,10 V và đọc giao điểm với trục điện áp.','VGS (V)','√ID (√µA)'),
    Study('mos-output-knee','Điểm gối và điện trở ra','MOSFET','VGS',(.9,1.2,1.6),'V',
          'Kéo đầu dò dọc đường ID–VDS. So điểm gối VGS − VTH với độ dốc vùng bão hòa.','VDS (V)','ID (µA)'),
    Study('mos-body-effect','Dịch ngưỡng do body bias','MOSFET','VSB',(0,.3,.6,.9),'V',
          'Tăng VSB sẽ đẩy VTH lên và giảm dòng tại cùng VGS. Các đường được chạy độc lập.','VGS (V)','ID (µA)'),
    Study('mos-gm-id-width','Bản đồ gm/ID theo bề rộng kênh','MOSFET','W',(1,2,4,8),'µm',
          'Đổi W để so ID và độ lợi chuyển dẫn trên mỗi dòng. gm tính bằng sai phân trung tâm.','VGS (V)','gm/ID (V⁻¹)'),
    Study('diode-series-differential','Điện trở vi sai diode','Diode','RS',(0.01,5,25),'Ω',
          'Tìm độ dốc dV/dI tại dòng chọn. Dòng phân cực được quét trực tiếp.','ID (mA)','dV/dI (Ω)'),
    Study('diode-recovery-charge','Xung phục hồi ngược diode','Diode','TT',(0,2,8),'ns',
          'Đảo phân cực và tích phân phần dòng ngược. TT là tham số mô hình, không phải thời gian phục hồi đo được.','Thời gian (ns)','ID (mA)'),
    Study('inverter-noise-margin-vdd','Biên nhiễu inverter theo VDD','CMOS','VDD',(1.2,1.5,1.8,2.1),'V',
          'Đọc VIL và VIH tại hai điểm dVout/dVin = −1. So khoảng dự trữ nhiễu mức thấp và cao.','VIN (V)','VOUT (V)'),
    Study('inverter-switch-energy-load','Năng lượng đóng cắt theo tải','CMOS','CL',(5,15,35),'fF',
          'Đo năng lượng nguồn trên một chu kỳ đầy đủ, rồi so với CL·VDD².','Thời gian (ns)','Năng lượng tích lũy (fJ)'),
    Study('inverter-slew-overlap','Dòng chồng dẫn theo slew','CMOS','Rise/fall',(.1,.5,2),'ns',
          'Trong phép thử tải 1 fF, min(IP, IN) ước tính dòng xuyên nguồn tức thời khi hai transistor cùng dẫn.','Thời gian (ns)','Dòng chồng dẫn (µA)'),
    Study('inverter-delay-temperature','Độ trễ inverter theo nhiệt độ','CMOS','Nhiệt độ',(-20,27,75,125),'°C',
          'Đo riêng hai cạnh tại 50% VDD trong mô hình Level 1.','Thời gian (ns)','V (V)'),
]

def control(analysis, signals):
    return f".control\nset wr_singlescale\nset wr_vecnames\n{analysis}\n{signals}\nquit\n.endc\n.end\n"

def mos_des(deck_index,value):
    vds=value if deck_index==0 else 1.4
    vgs=value if deck_index==1 else 0
    body=-value if deck_index==2 else 0
    width=value if deck_index==3 else 2
    circuit=f"VD d 0 {vds}\nVG g 0 {vgs}\nVB b 0 {body}\nM1 d g 0 b nmod W={width}u L=1u\n{NMOS}\n"
    analysis='dc VD 0 1.8 0.01' if deck_index==1 else 'dc VG 0 1.8 0.01'
    return circuit+control(analysis,'let drain = -i(VD)\nwrdata trace.txt drain')

def diode_des(index,value):
    if index==4:
        return (f"IBIAS 0 a 0\nD1 a 0 diode\n.model diode D (IS=1e-14 N=1.2 RS={value})\n.temp 27\n"+
                control('dc IBIAS 0.0001 0.02 0.0001','wrdata trace.txt v(a)'))
    return (f"VDRV in 0 PULSE(0.9 -1 20n .1n .1n 60n 100n)\nR1 in a 30\nD1 a 0 diode\n"
            f".model diode D (IS=1e-14 N=1 TT={value}n CJO=0)\n.temp 27\n.options method=gear maxord=2 reltol=1e-5\n"+
            control('tran .02n 74n 0 .02n','wrdata trace.txt i(VDRV) v(a)'))

def inverter_des(index,value):
    vdd=value if index==6 else 1.8
    load=value if index==7 else 1 if index==8 else 20
    slew=value if index==8 else .1
    temp=value if index==9 else 27
    vin='VIN in 0 0' if index==6 else f'VIN in 0 PULSE(0 {vdd} 4n {slew}n {slew}n 8n 25n)'
    core=(f"VDD supply 0 {vdd}\n{vin}\nVPM supply ps 0\nVNM ns 0 0\n"
          f"MP out in ps supply pmod W=4u L=1u\nMN out in ns 0 nmod W=2u L=1u\n"
          f"CL out 0 {load}f\n{NMOS}\n{PMOS}\n.temp {temp}\n")
    if index==6:
        return core+control(f'dc VIN 0 {vdd} 0.002','wrdata trace.txt v(out)')
    return core+control('tran 0.01n 22n','wrdata trace.txt v(in) v(out) i(VPM) i(VNM)')

def netlist(i,value):
    study=METHODS[i]
    body=mos_des(i,value) if i<4 else diode_des(i,value) if i<6 else inverter_des(i,value)
    return f"Day 11 - {study.slug} - {study.control}={value} {study.units}\n"+body
