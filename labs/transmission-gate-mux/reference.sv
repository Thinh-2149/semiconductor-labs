// Mux truth table
module experiment;
initial begin
  $dumpfile("reference.vcd");
  $dumpvars(0, experiment);
end

reg clk=0; reg a,b,sel; wire y;
integer i;
assign y=sel?b:a;
task tick; begin #1;clk=1;#1;clk=0;#1;end endtask
initial begin
for(i=0;i<8;i=i+1) begin {a,b,sel}=i; #1; if(y!==((a&~sel)|(b&sel))) $fatal; $display("ROW %0d %0d %0d %0d",a,b,sel,y); end
$display("CHECK_OK"); $finish; end
endmodule
