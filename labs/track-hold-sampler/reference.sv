// Track/hold phase control
module experiment;
initial begin
  $dumpfile("reference.vcd");
  $dumpvars(0, experiment);
end

reg clk=0,rst=1; reg [2:0] phase; wire track,valid;
integer i;
always @(posedge clk) if(rst) phase<=0; else phase<=phase+1; assign track=phase<4; assign valid=phase==4;
task tick; begin #1;clk=1;#1;clk=0;#1;end endtask
initial begin
tick; rst=0; for(i=0;i<8;i=i+1) begin if(track!==(i<4)||valid!==(i==4)) $fatal; $display("ROW %0d %0d %0d",i,track,valid); tick; end
$display("CHECK_OK"); $finish; end
endmodule
