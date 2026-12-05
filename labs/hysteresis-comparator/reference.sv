// Quantized hysteresis reference
module experiment;
initial begin
  $dumpfile("reference.vcd");
  $dumpvars(0, experiment);
end

reg clk=0,rst=1,q; reg [7:0] sample;
integer i;
always @(posedge clk) if(rst) q<=0; else if(sample>=150) q<=1; else if(sample<=100) q<=0;
task tick; begin #1;clk=1;#1;clk=0;#1;end endtask
initial begin
tick; rst=0; for(i=0;i<5;i=i+1) begin case(i) 0:sample=120;1:sample=160;2:sample=125;3:sample=95;4:sample=125;endcase tick; if(q!==((i==1)||(i==2))) $fatal; $display("ROW %0d %0d %0d",i,sample,q); end
$display("CHECK_OK"); $finish; end
endmodule
