# Cluster detector

Count failed neighbors in an eight-site ring. Only a failing center with enough failing neighbors raises an alert. Map edges are zero padded.

Min neighbors = [2, 4, 6]. Outputs u, v, flag = Neighbors, Center fail, Cluster. Synchronous reset before each 256-site frame. Vector fields are rst x y sample bad ring cfg expected_u expected_v expected_flag. Run python3 run.py from the Day 23 directory first to generate vectors.txt. Then run iverilog -g2012 -s tb -o sim.vvp rtl.sv tb.sv and vvp sim.vvp in this directory.
