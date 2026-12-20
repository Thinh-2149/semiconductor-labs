module sensor_9(input wire clk,rst,mark,
    input wire [11:0] x, input wire [15:0] a,b,
    output reg signed [15:0] y,aux, output reg flag);
  wire [31:0] uv = x*32'd40;
  always @(posedge clk) begin
    if(rst) begin y<=0; aux<=0; flag<=0;  end
    else begin
      aux<=uv>100000 ? (uv-100000)/385 : 0;
      y<=uv>100000+a ? (uv-100000-a)/385 : 0;
      flag<=a!=0;
    end
  end
endmodule
