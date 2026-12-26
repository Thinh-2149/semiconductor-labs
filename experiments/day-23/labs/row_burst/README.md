# Row streak

Track consecutive failed sites along a row. The streak resets on a good site or a new row. Peak includes the current site.

Run length = [2, 3, 5]. Outputs u, v, flag = Streak, Row peak, Burst. Synchronous reset before each 256-site frame. Vector fields are rst x y sample bad ring cfg expected_u expected_v expected_flag. Run python3 run.py from the Day 23 directory first to generate vectors.txt. Then run iverilog -g2012 -s tb -o sim.vvp rtl.sv tb.sv and vvp sim.vvp in this directory.
