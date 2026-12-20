# Lọc nhiễu xung

Chọn trung vị của ba mẫu gần nhất. Hai mẫu đầu chưa hợp lệ. Xung nhiễu được chèn có chủ đích.

Input source: ntc-beta. See run.py stim() for scaling and synthetic events. Outputs y, aux, flag: Trung vị, Mẫu giữa, Hợp lệ. Rising edge, synchronous active-high reset. Each row in actual.csv is sampled after the edge.

Run iverilog -g2012 -s tb -o sim.vvp rtl.sv tb.sv then vvp sim.vvp. See vectors.txt for x, a, b, mark, reset and the three expected outputs.
