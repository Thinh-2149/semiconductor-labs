// SAR decisions
module experiment;
initial begin
  $dumpfile("reference.vcd");
  $dumpvars(0, experiment);
end

reg clk=0,rst=1; reg [7:0] acc,mask; wire [7:0] trial; wire keep;
integer i;
assign trial=acc|mask; assign keep=trial<=173; always @(posedge clk) if(rst) begin mask<=128;acc<=0;end else begin if(keep) acc<=trial; mask<=mask>>1; end
task tick; begin #1;clk=1;#1;clk=0;#1;end endtask
initial begin
tick;rst=0; for(i=7;i>=0;i=i-1) begin $display("ROW %0d %0d %0d",i,trial,keep); tick; end if(acc!=173) $fatal;
$display("CHECK_OK"); $finish; end
endmodule
