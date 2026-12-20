module sensor_5(input wire clk,rst,mark,
    input wire [11:0] x, input wire [15:0] a,b,
    output reg signed [15:0] y,aux, output reg flag);
  wire signed [15:0] pole = x>2128 ? 16'sd1 : x<1968 ? -16'sd1 : aux;
  always @(posedge clk) begin
    if(rst) begin y<=0; aux<=0; flag<=0;  end
    else begin
      flag<=aux!=0 && pole!=aux;
      if(aux!=0 && pole!=aux) y<=y+1;
      aux<=pole;
    end
  end
endmodule
