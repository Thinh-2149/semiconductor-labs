# Guard band

Nominal codes are 80 through 160 inclusive. Shrink both sides by the margin and send borderline codes for retest.

Margin = [2, 8, 16]. Outputs u, v, flag = Code, Class, Retest. Synchronous reset before each 256-site frame. Vector fields are rst x y sample bad ring cfg expected_u expected_v expected_flag. Run python3 run.py from the Day 23 directory first to generate vectors.txt. Then run iverilog -g2012 -s tb -o sim.vvp rtl.sv tb.sv and vvp sim.vvp in this directory.
