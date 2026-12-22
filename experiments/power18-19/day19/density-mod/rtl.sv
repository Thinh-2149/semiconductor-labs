module power_4(input wire clk,rst,clear,input wire [7:0] x,cfg,
  output reg [15:0] y,aux, output reg flag);
  wire [8:0] acc=aux[7:0]+cfg;
  always @(posedge clk) begin
    if(rst) begin y<=0; aux<=0; flag<=0;  end
    else begin
      aux<=acc[7:0]; y<=acc[8]; flag<=acc[8];
    end
  end
endmodule
