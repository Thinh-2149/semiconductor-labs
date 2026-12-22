# Giữ reset khi sụt áp

Sụt dưới mã 150 sẽ giữ reset tại cạnh clock kế tiếp. Cần đủ nhịp tốt liên tục để nhả.

Nhịp ổn định = [2, 4, 8]. Outputs y, aux, flag = Reset, Liên tiếp, Nhả reset. Synchronous reset, stable cfg per run. Inputs x, cfg, clear, rst precede three expected outputs in vectors.txt. Run iverilog -g2012 -s tb -o sim.vvp rtl.sv tb.sv then vvp sim.vvp.
