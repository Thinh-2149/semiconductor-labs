# Điều chế mật độ

Bộ tích lũy 8 bit phát một xung khi tràn. Đếm xung để thấy tỉ lệ mã đặt trên 256.

Mã đặt = [40, 104, 200]. Outputs y, aux, flag = Xung, Phần dư, Tràn. Synchronous reset, stable cfg per run. Inputs x, cfg, clear, rst precede three expected outputs in vectors.txt. Run iverilog -g2012 -s tb -o sim.vvp rtl.sv tb.sv then vvp sim.vvp.
