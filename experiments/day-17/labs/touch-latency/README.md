# Đo thời gian chạm

Đếm nhịp 0,1 µs từ đầu phép đo đến mẫu đầu tiên đạt mã 2048. Khóa kết quả đến khi reset.

Input source: touch-rc. See run.py stim() for scaling and synthetic events. Outputs y, aux, flag: Nhịp chốt, Đã khóa, Vừa chốt. Rising edge, synchronous active-high reset. Each row in actual.csv is sampled after the edge.

Run iverilog -g2012 -s tb -o sim.vvp rtl.sv tb.sv then vvp sim.vvp. See vectors.txt for x, a, b, mark, reset and the three expected outputs.
