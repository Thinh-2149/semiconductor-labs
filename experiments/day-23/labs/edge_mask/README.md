# Center rule

A die is eligible when its center falls inside the circular test area. Distances use half-pitch units.

Radius ×2 = [13, 15, 16]. Outputs u, v, flag = Distance², Limit², Eligible. Synchronous reset before each 256-site frame. Vector fields are rst x y sample bad ring cfg expected_u expected_v expected_flag. Run python3 run.py from the Day 23 directory first to generate vectors.txt. Then run iverilog -g2012 -s tb -o sim.vvp rtl.sv tb.sv and vvp sim.vvp in this directory.
