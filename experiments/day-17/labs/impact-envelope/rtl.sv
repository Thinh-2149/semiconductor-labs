module sensor_6(input wire clk,rst,mark,
    input wire [11:0] x, input wire [15:0] a,b,
    output reg signed [15:0] y,aux, output reg flag);
  wire [15:0] fall = y>35 ? y-35 : 0;
  always @(posedge clk) begin
    if(rst) begin y<=0; aux<=0; flag<=0;  end
    else begin
      aux<=y; flag<=x>fall;
      y<=x>fall ? x : fall;
    end
  end
endmodule
