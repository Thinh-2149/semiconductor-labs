// Thermometer validity
module experiment;
initial begin
  $dumpfile("reference.vcd");
  $dumpvars(0, experiment);
end

reg clk=0; reg [6:0] word; wire valid; integer count,k,j;
integer i;
assign valid=(word & (word+7'd1))==0; always @* begin count=0; for(k=0;k<7;k=k+1) count=count+word[k]; end
task tick; begin #1;clk=1;#1;clk=0;#1;end endtask
initial begin
for(i=0;i<128;i=i+1) begin word=i; #1; if(valid!==(i==((1<<count)-1))) $fatal; if(valid || i==11) $display("ROW %07b %0d %0d",word,count,valid); end
$display("CHECK_OK"); $finish; end
endmodule
