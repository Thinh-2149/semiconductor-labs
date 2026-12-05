// Capture FIFO and IRQ
module experiment;
initial begin
  $dumpfile("reference.vcd");
  $dumpvars(0, experiment);
end

reg clk=0,rst=1,push=0,rd=0,clear=0,irq;reg [7:0] data,m0,m1,last;reg [1:0] count;
integer i;
always @(posedge clk) if(rst)begin count<=0;irq<=0;last<=0;end else begin if(clear)irq<=0;if(push)begin if(count==2)irq<=1;else begin if(count==0)m0<=data;else m1<=data;count<=count+1;end end else if(rd&&count!=0)begin last<=m0;m0<=m1;count<=count-1;end end
task tick; begin #1;clk=1;#1;clk=0;#1;end endtask
initial begin
tick;rst=0;for(i=0;i<7;i=i+1)begin push=i<3||i==5;rd=i==3||i==4||i==6;clear=i==5;data=i==5?90:48+i;tick;if(i==2&&(!irq||count!=2))$fatal;if(i==3&&last!=48)$fatal;if(i==4&&last!=49)$fatal;if(i==6&&(irq||last!=90))$fatal;$display("ROW %0d %0d %0d %0d",i,count,irq,last);end
$display("CHECK_OK"); $finish; end
endmodule
