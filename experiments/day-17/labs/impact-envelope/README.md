# Giữ đỉnh có suy giảm

Mỗi nhịp, đỉnh cũ giảm 35 mã. Một mẫu lớn hơn mức còn lại sẽ nạp lại bộ giữ đỉnh.

Input source: piezo-relax. See run.py stim() for scaling and synthetic events. Outputs y, aux, flag: Đường bao, Đỉnh trước, Nạp lại. Rising edge, synchronous active-high reset. Each row in actual.csv is sampled after the edge.

Run iverilog -g2012 -s tb -o sim.vvp rtl.sv tb.sv then vvp sim.vvp. See vectors.txt for x, a, b, mark, reset and the three expected outputs.
