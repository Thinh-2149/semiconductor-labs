// Nested gate/drain sweep
module experiment;
initial begin
  $dumpfile("reference.vcd");
  $dumpvars(0, experiment);
end

reg clk=0,rst=1; reg [1:0] g,d;
integer i;
always @(posedge clk) if(rst) begin g<=0; d<=0; end else if(d==3) begin d<=0; g<=g==2?0:g+1; end else d<=d+1;
task tick; begin #1;clk=1;#1;clk=0;#1;end endtask
initial begin
tick; rst=0; for(i=0;i<12;i=i+1) begin if(g!=i/4||d!=i%4) $fatal; $display("ROW %0d %0d %0d",i,g,d); tick; end
$display("CHECK_OK"); $finish; end
endmodule
