# Median filter

Sort the center and its four axial neighbors. Keep the middle value to suppress impulse noise.

Combinational 8-bit kernel. Input a through i is a row-major window with e at its center. For RGB use d/e/f. The final two vector columns hold gain and expected y. Run python3 verify.py from the Day 21 directory first to generate vectors.txt. Then run iverilog -g2012 -s tb -o sim.vvp rtl.sv tb.sv then vvp sim.vvp in this directory.
