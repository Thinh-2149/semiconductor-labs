module power_0(input wire clk,rst,clear,input wire [7:0] x,cfg,
  output reg [15:0] y,aux, output reg flag);
  wire [9:0] sum=y+cfg;
  always @(posedge clk) begin
    if(rst) begin y<=0; aux<=0; flag<=0;  end
    else begin
      aux<=180; y<=!x ? 0 : sum>=180 ? 180 : sum;
      flag<=x!=0 && sum>=180;
    end
  end
endmodule
