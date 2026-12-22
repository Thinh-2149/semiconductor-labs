# Tích lũy quá dòng

Cộng bình phương mã dòng rồi trừ 9 mỗi nhịp. Chặn dưới 0, bão hòa ở 255. Lỗi giữ đến lệnh xóa.

Mức ngắt = [80, 140, 220]. Outputs y, aux, flag = Tích lũy, I², Ngắt. Synchronous reset, stable cfg per run. Inputs x, cfg, clear, rst precede three expected outputs in vectors.txt. Run iverilog -g2012 -s tb -o sim.vvp rtl.sv tb.sv then vvp sim.vvp.
