`timescale 1ns/1ps
module tb;
 reg clk=0,rst,clear;
 reg [7:0] x,cfg;
 wire [15:0] y,aux;
 wire flag;
 integer fd,fo,k,rc,ey,eu,ef;
 power_0 dut(.*);
 initial begin
   fd=$fopen("vectors.txt","r"); fo=$fopen("actual.csv","w");
   $dumpfile("wave.vcd"); $dumpvars(0,tb);
   $fdisplay(fo,"cycle,x,cfg,clear,rst,y,aux,flag");
   for(k=0;k<1254;k=k+1) begin
     rc=$fscanf(fd,"%d %d %d %d %d %d %d",x,cfg,clear,rst,ey,eu,ef);
     if(rc!=7)$fatal(1,"input");
     #5 clk=1; #1;
     if(y!==ey[15:0] || aux!==eu[15:0] || flag!==ef[0]) $fatal(1,"cycle %d actual %d %d %d expected %d %d %d",k,y,aux,flag,ey,eu,ef);
     $fdisplay(fo,"%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d",k,x,cfg,clear,rst,y,aux,flag);
     #4 clk=0;
   end
   $display("PASS 1254 cycles"); $finish;
 end
endmodule
