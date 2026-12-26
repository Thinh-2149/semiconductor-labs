# Parallel probe mask

Enable the first N adjacent contacts. A head is blocked at the row boundary or when its site is outside the radius. Bit zero is the anchor.

Active heads = [2, 3, 4]. Outputs u, v, flag = Mask, Count, All on. Synchronous reset before each 256-site frame. Vector fields are rst x y sample bad ring cfg expected_u expected_v expected_flag. Run python3 run.py from the Day 23 directory first to generate vectors.txt. Then run iverilog -g2012 -s tb -o sim.vvp rtl.sv tb.sv and vvp sim.vvp in this directory.
