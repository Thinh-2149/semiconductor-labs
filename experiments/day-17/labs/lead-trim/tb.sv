`timescale 1ns/1ps
module tb;
  reg clk=0,rst,mark;
  reg [11:0] x;
  reg [15:0] a,b;
  wire signed [15:0] y,aux;
  wire flag;
  integer fd,logfile,n,ey,ea,ef,k;
  sensor_9 dut(.*);
  initial begin
    fd=$fopen("vectors.txt","r");
    logfile=$fopen("actual.csv","w");
    $dumpfile("waves.vcd"); $dumpvars(0,tb);
    $fdisplay(logfile,"cycle,x,a,b,mark,reset,y,aux,flag");
    for(k=0;k<803;k=k+1) begin
      n=$fscanf(fd,"%d %d %d %d %d %d %d %d",x,a,b,mark,rst,ey,ea,ef);
      if(n!=8) $fatal(1,"bad input");
      #5 clk=1; #1;
      if(y!==ey[15:0] || aux!==ea[15:0] || flag!==ef[0])
        $fatal(1,"cycle %0d expected %0d %0d %0d got %0d %0d %0d",k,ey,ea,ef,y,aux,flag);
      $fdisplay(logfile,"%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d",k,x,a,b,mark,rst,y,aux,flag);
      #4 clk=0;
    end
    $display("PASS 803 cycles"); $finish;
  end
endmodule
