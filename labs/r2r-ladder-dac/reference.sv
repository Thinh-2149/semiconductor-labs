// DAC code sequencer
module experiment;
initial begin
  $dumpfile("reference.vcd");
  $dumpvars(0, experiment);
end

reg clk=0,rst=1; reg [3:0] code;
integer i;
always @(posedge clk) if(rst) code<=0; else code<=code+1;
task tick; begin #1;clk=1;#1;clk=0;#1;end endtask
initial begin
tick; rst=0; for(i=0;i<16;i=i+1) begin if(code!==i[3:0]) $fatal; $display("ROW %0d %04b %0d",i,code,code[3]); tick; end
$display("CHECK_OK"); $finish; end
endmodule
