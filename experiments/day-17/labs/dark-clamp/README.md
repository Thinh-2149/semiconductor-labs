# Khử dòng tối

Trừ nền đã đo. Nếu tín hiệu thấp hơn nền, đầu ra giữ ở 0 thay vì tràn số.

Input source: photo-tia. See run.py stim() for scaling and synthetic events. Outputs y, aux, flag: Sau bù, Mức tối, Mẫu bị chặn. Rising edge, synchronous active-high reset. Each row in actual.csv is sampled after the edge.

Run iverilog -g2012 -s tb -o sim.vvp rtl.sv tb.sv then vvp sim.vvp. See vectors.txt for x, a, b, mark, reset and the three expected outputs.
