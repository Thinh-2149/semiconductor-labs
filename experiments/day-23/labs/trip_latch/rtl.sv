module trip_latch(input wire clk,rst,bad, input wire [3:0] x,y,
 input wire [7:0] sample,ring,cfg, output reg [9:0] u,v, output reg flag);

always @(posedge clk) begin
 if(rst) begin u<=0; v<=0; flag<=0; end
 else begin
  if (!flag) begin
  u<=bad ? u+1 : 0;
  if (bad && u+1>=cfg) begin flag<=1; v<={y,x}; end
end
 end
end
endmodule
