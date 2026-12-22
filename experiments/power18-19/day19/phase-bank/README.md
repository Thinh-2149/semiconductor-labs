# Bốn pha lệch nhau

Bốn kênh bật cách nhau 4 nhịp trong chu kỳ 16. Cờ báo khi nhiều kênh cùng bật.

Độ rộng = [2, 4, 7]. Outputs y, aux, flag = Mặt nạ, Pha, Chồng pha. Synchronous reset, stable cfg per run. Inputs x, cfg, clear, rst precede three expected outputs in vectors.txt. Run iverilog -g2012 -s tb -o sim.vvp rtl.sv tb.sv then vvp sim.vvp.
