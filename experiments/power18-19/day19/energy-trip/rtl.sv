module power_8(input wire clk,rst,clear,input wire [7:0] x,cfg,
  output reg [15:0] y,aux, output reg flag);
  wire [15:0] sq=x*x;
wire [16:0] total=y+sq;
wire [7:0] next_e=total<=9 ? 0 : total>=264 ? 255 : total-9;
  always @(posedge clk) begin
    if(rst) begin y<=0; aux<=0; flag<=0;  end
    else begin
      aux<=sq;
      if(clear) begin y<=0; flag<=0; end
      else begin y<=next_e; flag<=flag || next_e>=cfg; end
    end
  end
endmodule
