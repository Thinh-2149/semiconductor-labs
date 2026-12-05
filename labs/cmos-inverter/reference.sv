// Digital rail reference
module experiment;
initial begin
  $dumpfile("reference.vcd");
  $dumpvars(0, experiment);
end

reg clk=0; reg a; wire y;
integer i;
assign y=~a;
task tick; begin #1;clk=1;#1;clk=0;#1;end endtask
initial begin
for(i=0;i<4;i=i+1) begin a=i%2; #1; if(y===a) $fatal; $display("ROW %0d %0d %0d",i,a,y); end
$display("CHECK_OK"); $finish; end
endmodule
