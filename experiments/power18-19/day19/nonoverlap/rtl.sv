module power_2(input wire clk,rst,clear,input wire [7:0] x,cfg,
  output reg [15:0] y,aux, output reg flag);
  reg last; reg [7:0] wait_n;
  always @(posedge clk) begin
    if(rst) begin y<=0; aux<=0; flag<=0; last<=0; wait_n<=0; end
    else begin
      last<=x[0];
      if(x[0]!=last) begin wait_n<=cfg-1; y<=0; aux<=0; flag<=1; end
      else if(wait_n!=0) begin wait_n<=wait_n-1; y<=0; aux<=0; flag<=1; end
      else begin y<=x[0]; aux<=!x[0]; flag<=0; end
    end
  end
endmodule
