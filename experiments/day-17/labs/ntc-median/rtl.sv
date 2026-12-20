module sensor_8(input wire clk,rst,mark,
    input wire [11:0] x, input wire [15:0] a,b,
    output reg signed [15:0] y,aux, output reg flag);
  reg [11:0] d1,d2;
  reg [1:0] count;
  wire [11:0] lo = d1<d2 ? d1:d2;
  wire [11:0] hi = d1>d2 ? d1:d2;
  always @(posedge clk) begin
    if(rst) begin y<=0; aux<=0; flag<=0; d1<=0; d2<=0; count<=0; end
    else begin
      d2<=d1; d1<=x; aux<=d1; flag<=count==2;
      if(count<2) count<=count+1;
      if(count==2) y<=x<lo ? lo : x>hi ? hi : x;
      else y<=0;
    end
  end
endmodule
