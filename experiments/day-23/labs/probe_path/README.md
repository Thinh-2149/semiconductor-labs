# Probe coordinates

Convert the visit index to a serpentine route. Choose horizontal, vertical or mirrored rows. A turn marks the end of a line.

Route = [0, 1, 2]. Outputs u, v, flag = Probe X, Probe Y, Turn. Synchronous reset before each 256-site frame. Vector fields are rst x y sample bad ring cfg expected_u expected_v expected_flag. Run python3 run.py from the Day 23 directory first to generate vectors.txt. Then run iverilog -g2012 -s tb -o sim.vvp rtl.sv tb.sv and vvp sim.vvp in this directory.
