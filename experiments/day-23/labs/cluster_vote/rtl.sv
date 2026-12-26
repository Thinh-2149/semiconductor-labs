module cluster_vote(input wire clk,rst,bad, input wire [3:0] x,y,
 input wire [7:0] sample,ring,cfg, output reg [9:0] u,v, output reg flag);
wire [3:0] count=ring[0]+ring[1]+ring[2]+ring[3]+ring[4]+ring[5]+ring[6]+ring[7];
always @(posedge clk) begin
 if(rst) begin u<=0; v<=0; flag<=0; end
 else begin
  u<=count; v<=bad; flag<=bad && count>=cfg;
 end
end
endmodule
