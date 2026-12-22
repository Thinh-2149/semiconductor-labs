# Khởi động mềm

EN bật cho phép tăng từng bước tới 180. Tắt EN xóa mức đặt.

Bước tăng = [3, 7, 13]. Outputs y, aux, flag = Mức đặt, Giới hạn, Đạt đích. Synchronous reset, stable cfg per run. Inputs x, cfg, clear, rst precede three expected outputs in vectors.txt. Run iverilog -g2012 -s tb -o sim.vvp rtl.sv tb.sv then vvp sim.vvp.
