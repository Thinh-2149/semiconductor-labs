# Khoảng chết

Mỗi lần đổi lệnh, cả hai gate tắt đủ số nhịp đã chọn. Lệnh mới trong khoảng trống khởi động lại bộ đếm.

Nhịp trống = [1, 2, 4]. Outputs y, aux, flag = Gate H, Gate L, Cả hai tắt. Synchronous reset, stable cfg per run. Inputs x, cfg, clear, rst precede three expected outputs in vectors.txt. Run iverilog -g2012 -s tb -o sim.vvp rtl.sv tb.sv then vvp sim.vvp.
