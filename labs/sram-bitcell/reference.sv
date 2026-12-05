// Bit-cell phase sequencer
module experiment;
initial begin
  $dumpfile("reference.vcd");
  $dumpvars(0, experiment);
end

reg clk=0,rst=1;reg [2:0] phase;reg q;wire wl,pc;
integer i;
assign wl=phase==1||phase==4; assign pc=phase==3; always @(posedge clk) if(rst) begin phase<=0;q<=0;end else begin if(phase==1) q<=1; phase<=phase+1;end
task tick; begin #1;clk=1;#1;clk=0;#1;end endtask
initial begin
tick; rst=0; for(i=0;i<6;i=i+1) begin if(wl&&pc) $fatal; $display("ROW %0d %0d %0d %0d",phase,wl,pc,q);tick;end if(!q) $fatal;
$display("CHECK_OK"); $finish; end
endmodule
