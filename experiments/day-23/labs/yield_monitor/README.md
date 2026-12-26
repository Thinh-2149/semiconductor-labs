# Running yield

Count tested and passing sites. Compare 100 × passes with target × total without division. The flag means below target.

Target % = [80, 90, 95]. Outputs u, v, flag = Pass, Tested, Low yield. Synchronous reset before each 256-site frame. Vector fields are rst x y sample bad ring cfg expected_u expected_v expected_flag. Run python3 run.py from the Day 23 directory first to generate vectors.txt. Then run iverilog -g2012 -s tb -o sim.vvp rtl.sv tb.sv and vvp sim.vvp in this directory.
