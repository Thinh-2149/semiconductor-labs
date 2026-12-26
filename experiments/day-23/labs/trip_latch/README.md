# Fail-stop controller

Latch stop after N consecutive failures across rows. Frozen count and trip address remain until reset. Subsequent samples are ignored.

Trip count = [3, 5, 7]. Outputs u, v, flag = Streak, Trip ID, Stopped. Synchronous reset before each 256-site frame. Vector fields are rst x y sample bad ring cfg expected_u expected_v expected_flag. Run python3 run.py from the Day 23 directory first to generate vectors.txt. Then run iverilog -g2012 -s tb -o sim.vvp rtl.sv tb.sv and vvp sim.vvp in this directory.
