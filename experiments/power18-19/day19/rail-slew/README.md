# Bám điện áp

Đầu ra tiến gần yêu cầu theo cả hai chiều. Mỗi nhịp chỉ được đổi tối đa một bước.

Bước tối đa = [4, 10, 20]. Outputs y, aux, flag = Mức ra, Đích, Đã bám. Synchronous reset, stable cfg per run. Inputs x, cfg, clear, rst precede three expected outputs in vectors.txt. Run iverilog -g2012 -s tb -o sim.vvp rtl.sv tb.sv then vvp sim.vvp.
