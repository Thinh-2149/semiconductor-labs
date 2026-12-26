module tb;
reg clk=0,rst,bad;
reg [7:0] sample,ring,cfg;
reg [3:0] x,y;
wire [9:0] u,v;
wire flag;
integer a,b,c,fd,fo,n,r;
yield_monitor dut(.*);
initial begin
 fd=$fopen("vectors.txt","r"); fo=$fopen("actual.csv","w");
 for(n=0;n<3855;n=n+1) begin
   r=$fscanf(fd,"%d %d %d %d %d %d %d %d %d %d",rst,x,y,sample,bad,ring,cfg,a,b,c);
   #5 clk=1; #1;
   if(r!=10 || u!==a || v!==b || flag!==c) $fatal(1,"Mismatch at %d: %d %d %d expected %d %d %d",n,u,v,flag,a,b,c);
   $fdisplay(fo,"%0d,%0d,%0d,%0d",n,u,v,flag);
   #4 clk=0;
 end
 $display("PASS %d clocks",n); $finish;
end
endmodule
