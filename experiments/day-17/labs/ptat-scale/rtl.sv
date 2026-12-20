module sensor_3(input wire clk,rst,mark,
    input wire [11:0] x, input wire [15:0] a,b,
    output reg signed [15:0] y,aux, output reg flag);
  wire [31:0] product = (x-a)*32'd120;
  always @(posedge clk) begin
    if(rst) begin y<=0; aux<=0; flag<=0;  end
    else begin
      aux<=b-a; flag<=x<=a || x>=b;
      if (x<=a) y<=-20;
      else if(x>=b) y<=100;
      else y<=product/(b-a)-20;
    end
  end
endmodule
