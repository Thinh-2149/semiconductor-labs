# Trình tự cấp nguồn

Bật lần lượt ba đường nguồn. Mỗi bước cần tín hiệu nguồn tốt liên tục, mất tín hiệu sẽ tắt cả ba.

Thời gian chờ = [2, 5, 9]. Outputs y, aux, flag = Mặt nạ, Bộ đếm, Đủ nguồn. Synchronous reset, stable cfg per run. Inputs x, cfg, clear, rst precede three expected outputs in vectors.txt. Run iverilog -g2012 -s tb -o sim.vvp rtl.sv tb.sv then vvp sim.vvp.
