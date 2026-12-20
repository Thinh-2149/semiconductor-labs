# Hiệu chuẩn hai điểm

Đổi ΔVBE sang nhiệt độ bằng hai mốc −20 và 100 °C. Kết quả là số nguyên có dấu, làm tròn xuống.

Input source: delta-vbe-ptat. See run.py stim() for scaling and synthetic events. Outputs y, aux, flag: Nhiệt độ °C, Khoảng mã, Tại biên. Rising edge, synchronous active-high reset. Each row in actual.csv is sampled after the edge.

Run iverilog -g2012 -s tb -o sim.vvp rtl.sv tb.sv then vvp sim.vvp. See vectors.txt for x, a, b, mark, reset and the three expected outputs.
