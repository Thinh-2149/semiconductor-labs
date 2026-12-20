module sensor_0(input wire clk,rst,mark,
    input wire [11:0] x, input wire [15:0] a,b,
    output reg signed [15:0] y,aux, output reg flag);
  
  always @(posedge clk) begin
    if(rst) begin y<=0; aux<=0; flag<=0;  end
    else begin
      y <= x>a ? x-a : 0; aux <= a; flag <= x<a;
    end
  end
endmodule
