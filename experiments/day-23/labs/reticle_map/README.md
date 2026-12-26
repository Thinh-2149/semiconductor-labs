# Reticle address

Split the die address into a square exposure field and its local slot. Both IDs start at zero. The flag marks the first slot.

Field width = [2, 4, 8]. Outputs u, v, flag = Field, Slot, Origin. Synchronous reset before each 256-site frame. Vector fields are rst x y sample bad ring cfg expected_u expected_v expected_flag. Run python3 run.py from the Day 23 directory first to generate vectors.txt. Then run iverilog -g2012 -s tb -o sim.vvp rtl.sv tb.sv and vvp sim.vvp in this directory.
