# Bỏ xung theo tải

Mở chuỗi xung dưới ngưỡng thấp, ngừng ở ngưỡng cao hơn 24 mã. Phản hồi là tín hiệu thử định sẵn.

Ngưỡng dưới = [65, 95, 125]. Outputs y, aux, flag = Phát xung, Cho phép, Vừa khóa. Synchronous reset, stable cfg per run. Inputs x, cfg, clear, rst precede three expected outputs in vectors.txt. Run iverilog -g2012 -s tb -o sim.vvp rtl.sv tb.sv then vvp sim.vvp.
