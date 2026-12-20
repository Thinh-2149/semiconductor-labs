# Đếm lần đảo cực

Qua dải chết ±80 mã quanh 2048 mới đổi trạng thái. Lần nhận cực đầu tiên không tính là đảo.

Input source: hall-polarity. See run.py stim() for scaling and synthetic events. Outputs y, aux, flag: Số lần đảo, Cực ±1, Đảo cực. Rising edge, synchronous active-high reset. Each row in actual.csv is sampled after the edge.

Run iverilog -g2012 -s tb -o sim.vvp rtl.sv tb.sv then vvp sim.vvp. See vectors.txt for x, a, b, mark, reset and the three expected outputs.
