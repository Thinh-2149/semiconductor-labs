module sensor_1(input wire clk,rst,mark,
    input wire [11:0] x, input wire [15:0] a,b,
    output reg signed [15:0] y,aux, output reg flag);
  reg [15:0] position;
  always @(posedge clk) begin
    if(rst) begin y<=0; aux<=0; flag<=0; position<=0; end
    else begin
      position <= position + 1;
      flag <= x>y;
      if (x>y) begin y<=x; aux<=position; end
    end
  end
endmodule
