# Bù dây Pt100

Trừ mã của dây và mốc 100 mV. Nhân 1000 rồi chia 385 để suy ra °C từ số µV còn lại.

Input source: rtd-leads. See run.py stim() for scaling and synthetic events. Outputs y, aux, flag: Sau bù °C, Chưa bù °C, Đang bù. Rising edge, synchronous active-high reset. Each row in actual.csv is sampled after the edge.

Run iverilog -g2012 -s tb -o sim.vvp rtl.sv tb.sv then vvp sim.vvp. See vectors.txt for x, a, b, mark, reset and the three expected outputs.
