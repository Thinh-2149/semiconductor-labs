// Edge count inside a gate
module experiment;
initial begin
  $dumpfile("reference.vcd");
  $dumpvars(0, experiment);
end

reg clk=0,rst=1,en=0,sample=0; reg z; reg [4:0] count;
integer i;
always @(posedge clk) if(rst) begin z<=0; count<=0; end else begin z<=sample; if(en && sample && !z) count<=count+1; end
task tick; begin #1;clk=1;#1;clk=0;#1;end endtask
initial begin
tick; rst=0; for(i=0;i<11;i=i+1) begin en=i<8; sample=i%2; tick; $display("ROW %0d %0d %0d %0d",i,en,sample,count); end if(count!=4) $fatal;
$display("CHECK_OK"); $finish; end
endmodule
