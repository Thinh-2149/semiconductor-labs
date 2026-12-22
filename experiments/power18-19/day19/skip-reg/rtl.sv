module power_5(input wire clk,rst,clear,input wire [7:0] x,cfg,
  output reg [15:0] y,aux, output reg flag);
  reg phase;
wire permit=x<cfg ? 1'b1 : x>=cfg+24 ? 1'b0 : aux[0];
  always @(posedge clk) begin
    if(rst) begin y<=0; aux<=0; flag<=0; phase<=0; end
    else begin
      phase<=!phase; y<=permit && !phase; flag<=aux[0] && !permit; aux<=permit;
    end
  end
endmodule
