// Sweep sequencer
module experiment;
initial begin
  $dumpfile("reference.vcd");
  $dumpvars(0, experiment);
end

reg clk=0,rst=1,en=1; reg [3:0] idx;
integer i;
always @(posedge clk) if(rst) idx<=0; else if(en) idx<=idx+1;
task tick; begin #1;clk=1;#1;clk=0;#1;end endtask
initial begin
tick; rst=0; for(i=1;i<=8;i=i+1) begin tick; if(idx!=i) $fatal; $display("ROW %0d %0d",i,idx); end
$display("CHECK_OK"); $finish; end
endmodule
