# Speed grading

Synthetic delay in ps. Up to the limit is fast, the next 30 ps is standard. Higher delays fail.

Fast limit = [95, 110, 125]. Outputs u, v, flag = Delay, Bin, Reject. Synchronous reset before each 256-site frame. Vector fields are rst x y sample bad ring cfg expected_u expected_v expected_flag. Run python3 run.py from the Day 23 directory first to generate vectors.txt. Then run iverilog -g2012 -s tb -o sim.vvp rtl.sv tb.sv and vvp sim.vvp in this directory.
