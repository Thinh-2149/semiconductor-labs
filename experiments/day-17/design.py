# Synchronous, active-high reset. x is unsigned 12-bit.
spec=[
('dark-clamp','Khử dòng tối','Ánh sáng','Trừ nền đã đo. Nếu tín hiệu thấp hơn nền, đầu ra giữ ở 0 thay vì tràn số.','Sau bù','Mức tối','Mẫu bị chặn'),
('solar-argmax','Truy tìm đỉnh công suất','Ánh sáng','Giữ mã công suất lớn nhất từng gặp và vị trí của nó. Hai đỉnh bằng nhau giữ vị trí đầu tiên.','Đỉnh','Vị trí','Kỷ lục mới'),
('thermal-trip','Báo nóng ba nhịp','Nhiệt độ','VBE giảm khi nhiệt độ tăng. Ba mẫu dưới ngưỡng liên tiếp bật cảnh báo. Một mẫu an toàn xóa chuỗi.','Báo nóng','Chuỗi','Cạnh bật'),
('ptat-scale','Hiệu chuẩn hai điểm','Nhiệt độ','Đổi ΔVBE sang nhiệt độ bằng hai mốc −20 và 100 °C. Kết quả là số nguyên có dấu, làm tròn xuống.','Nhiệt độ °C','Khoảng mã','Tại biên'),
('strain-tare','Đặt lại điểm không','Đo vi sai','Lưu mẫu ở nhịp TARE. Kết quả có dấu bằng mã hiện tại trừ mốc vừa lưu.','Độ lệch','Mốc','TARE'),
('hall-reversals','Đếm lần đảo cực','Đo vi sai','Qua dải chết ±80 mã quanh 2048 mới đổi trạng thái. Lần nhận cực đầu tiên không tính là đảo.','Số lần đảo','Cực ±1','Đảo cực'),
('impact-envelope','Giữ đỉnh có suy giảm','Tín hiệu nhanh','Mỗi nhịp, đỉnh cũ giảm 35 mã. Một mẫu lớn hơn mức còn lại sẽ nạp lại bộ giữ đỉnh.','Đường bao','Đỉnh trước','Nạp lại'),
('touch-latency','Đo thời gian chạm','Tín hiệu nhanh','Đếm nhịp 0,1 µs từ đầu phép đo đến mẫu đầu tiên đạt mã 2048. Khóa kết quả đến khi reset.','Nhịp chốt','Đã khóa','Vừa chốt'),
('ntc-median','Lọc nhiễu xung','Điện trở','Chọn trung vị của ba mẫu gần nhất. Hai mẫu đầu chưa hợp lệ. Xung nhiễu được chèn có chủ đích.','Trung vị','Mẫu giữa','Hợp lệ'),
('lead-trim','Bù dây Pt100','Điện trở','Trừ mã của dây và mốc 100 mV. Nhân 1000 rồi chia 385 để suy ra °C từ số µV còn lại.','Sau bù °C','Chưa bù °C','Đang bù')]
# Extra registers, reset, clocked logic.
rtl=[
('','','y <= x>a ? x-a : 0; aux <= a; flag <= x<a;'),
('reg [15:0] position;','position<=0;',"""position <= position + 1;
      flag <= x>y;
      if (x>y) begin y<=x; aux<=position; end"""),
('','',"""if (x<a) begin
        if(aux<3) aux<=aux+1;
        y<=aux>=2; flag<=aux==2;
      end else begin y<=0; aux<=0; flag<=0; end"""),
('wire [31:0] product = (x-a)*32\'d120;','',"""aux<=b-a; flag<=x<=a || x>=b;
      if (x<=a) y<=-20;
      else if(x>=b) y<=100;
      else y<=product/(b-a)-20;"""),
('','',"""flag<=mark;
      if(mark) begin aux<=x; y<=0; end
      else y<=$signed({1'b0,x})-aux;"""),
("wire signed [15:0] pole = x>2128 ? 16'sd1 : x<1968 ? -16'sd1 : aux;",'',"""flag<=aux!=0 && pole!=aux;
      if(aux!=0 && pole!=aux) y<=y+1;
      aux<=pole;"""),
("wire [15:0] fall = y>35 ? y-35 : 0;",'',"""aux<=y; flag<=x>fall;
      y<=x>fall ? x : fall;"""),
("reg [15:0] ticks;","ticks<=0;","""flag<=0;
      if(!aux) begin
        if(x>=2048) begin y<=ticks; aux<=1; flag<=1; end
        else if(ticks<32767) ticks<=ticks+1;
      end"""),
("""reg [11:0] d1,d2;
  reg [1:0] count;
  wire [11:0] lo = d1<d2 ? d1:d2;
  wire [11:0] hi = d1>d2 ? d1:d2;""","d1<=0; d2<=0; count<=0;","""d2<=d1; d1<=x; aux<=d1; flag<=count==2;
      if(count<2) count<=count+1;
      if(count==2) y<=x<lo ? lo : x>hi ? hi : x;
      else y<=0;"""),
("wire [31:0] uv = x*32'd40;",'',"""aux<=uv>100000 ? (uv-100000)/385 : 0;
      y<=uv>100000+a ? (uv-100000-a)/385 : 0;
      flag<=a!=0;""")]
def module(i):
    regs,rst,logic=rtl[i]
    return f"""module sensor_{i}(input wire clk,rst,mark,
    input wire [11:0] x, input wire [15:0] a,b,
    output reg signed [15:0] y,aux, output reg flag);
  {regs}
  always @(posedge clk) begin
    if(rst) begin y<=0; aux<=0; flag<=0; {rst} end
    else begin
      {logic}
    end
  end
endmodule
"""
def reference(i,seq):
    y=aux=flag=0
    history=[]
    for x,a,b,m,reset in seq:
        if reset:
            history=[];y=aux=flag=0
        else:
            history.append(x)
            if i==0:y,aux,flag=max(x-a,0),a,x<a
            if i==1:y=max(history);aux=history.index(y);flag=aux==len(history)-1 and y>0
            if i==2:
                old=y
                aux=next((j for j,v in enumerate(history[-3:][::-1]) if v>=a),min(3,len(history)))
                y=int(aux==3);flag=y and not old
            if i==3:y=max(-20,min(100,(x-a)*120//(b-a)-20));aux=b-a;flag=x<=a or x>=b
            if i==4:
                if m:aux=x
                y=x-aux;flag=m
            if i==5:
                pole=next((1 if v>2048 else -1 for v in history[::-1] if abs(v-2048)>80),0)
                flag=aux*pole<0;y+=flag;aux=pole
            if i==6:
                aux=y;y=max([0]+[v-j*35 for j,v in enumerate(history[::-1])]);flag=x>max(0,aux-35)
            if i==7:
                hits=[j for j,v in enumerate(history) if v>=2048]
                y=hits[0] if hits else 0;aux=bool(hits);flag=hits and y==len(history)-1 if hits else False
            if i==8:
                flag=len(history)>=3;aux=history[-2] if len(history)>1 else 0;y=sorted(history[-3:])[1] if flag else 0
            if i==9:y=max(0,(40*x-a-100000)//385);aux=max(0,(40*x-100000)//385);flag=a!=0
        yield [int(y),int(aux),int(flag)]
