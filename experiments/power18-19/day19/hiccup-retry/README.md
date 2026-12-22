# Thử cấp lại

Khi mã dòng vượt 180, nghỉ đủ số nhịp rồi thử cấp lại một nhịp. Nếu lỗi còn, chu kỳ lặp lại.

Thời gian nghỉ = [3, 6, 10]. Outputs y, aux, flag = Cho cấp, Còn nghỉ, Thử lại. Synchronous reset, stable cfg per run. Inputs x, cfg, clear, rst precede three expected outputs in vectors.txt. Run iverilog -g2012 -s tb -o sim.vvp rtl.sv tb.sv then vvp sim.vvp.
