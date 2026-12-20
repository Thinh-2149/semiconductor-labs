# Truy tìm đỉnh công suất

Giữ mã công suất lớn nhất từng gặp và vị trí của nó. Hai đỉnh bằng nhau giữ vị trí đầu tiên.

Input source: solar-mpp. See run.py stim() for scaling and synthetic events. Outputs y, aux, flag: Đỉnh, Vị trí, Kỷ lục mới. Rising edge, synchronous active-high reset. Each row in actual.csv is sampled after the edge.

Run iverilog -g2012 -s tb -o sim.vvp rtl.sv tb.sv then vvp sim.vvp. See vectors.txt for x, a, b, mark, reset and the three expected outputs.
