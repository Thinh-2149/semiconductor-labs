module power_1(input wire clk,rst,clear,input wire [7:0] x,cfg,
  output reg [15:0] y,aux, output reg flag);
  wire [9:0] up=y+cfg;
wire [9:0] down=x+cfg;
  always @(posedge clk) begin
    if(rst) begin y<=0; aux<=0; flag<=0;  end
    else begin
      aux<=x; flag<=up>=x && down>=y;
      if(up<x) y<=up; else if(down<y) y<=y-cfg; else y<=x;
    end
  end
endmodule
