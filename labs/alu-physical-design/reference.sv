// Registered ALU output
module experiment;
initial begin
  $dumpfile("reference.vcd");
  $dumpvars(0, experiment);
end

reg clk=0; reg [3:0] a,b,y;reg [2:0] op;integer j,k,expv;
integer i;
always @(posedge clk) case(op)0:y<=a+b;1:y<=a-b;2:y<=a&b;3:y<=a|b;4:y<=a^b;5:y<=~a;6:y<=a<<1;7:y<=a>>1;endcase
task tick; begin #1;clk=1;#1;clk=0;#1;end endtask
initial begin
for(i=0;i<8;i=i+1)for(j=0;j<16;j=j+1)for(k=0;k<16;k=k+1)begin op=i;a=j;b=k;tick;case(i)0:expv=j+k;1:expv=j-k;2:expv=j&k;3:expv=j|k;4:expv=j^k;5:expv=15-j;6:expv=2*j;7:expv=j/2;endcase if(y!==(expv&15)) $fatal;if(j==7&&k==1)$display("ROW %0d %0d %0d %0d",op,a,b,y);end
$display("CHECK_OK"); $finish; end
endmodule
