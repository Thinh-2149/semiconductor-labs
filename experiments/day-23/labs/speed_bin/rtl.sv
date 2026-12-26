module speed_bin(input wire clk,rst,bad, input wire [3:0] x,y,
 input wire [7:0] sample,ring,cfg, output reg [9:0] u,v, output reg flag);

always @(posedge clk) begin
 if(rst) begin u<=0; v<=0; flag<=0; end
 else begin
  u<=sample; v<=sample<=cfg ? 0 : sample<=cfg+30 ? 1 : 2; flag<=sample>cfg+30;
 end
end
endmodule
