# Đặt lại điểm không

Lưu mẫu ở nhịp TARE. Kết quả có dấu bằng mã hiện tại trừ mốc vừa lưu.

Input source: strain-quarter. See run.py stim() for scaling and synthetic events. Outputs y, aux, flag: Độ lệch, Mốc, TARE. Rising edge, synchronous active-high reset. Each row in actual.csv is sampled after the edge.

Run iverilog -g2012 -s tb -o sim.vvp rtl.sv tb.sv then vvp sim.vvp. See vectors.txt for x, a, b, mark, reset and the three expected outputs.
