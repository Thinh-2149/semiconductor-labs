# Báo nóng ba nhịp

VBE giảm khi nhiệt độ tăng. Ba mẫu dưới ngưỡng liên tiếp bật cảnh báo. Một mẫu an toàn xóa chuỗi.

Input source: bjt-ctat. See run.py stim() for scaling and synthetic events. Outputs y, aux, flag: Báo nóng, Chuỗi, Cạnh bật. Rising edge, synchronous active-high reset. Each row in actual.csv is sampled after the edge.

Run iverilog -g2012 -s tb -o sim.vvp rtl.sv tb.sv then vvp sim.vvp. See vectors.txt for x, a, b, mark, reset and the three expected outputs.
