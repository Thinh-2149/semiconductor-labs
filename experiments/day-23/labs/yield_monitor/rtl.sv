module yield_monitor(input wire clk,rst,bad, input wire [3:0] x,y,
 input wire [7:0] sample,ring,cfg, output reg [9:0] u,v, output reg flag);
wire [9:0] good=u+(!bad);
wire [9:0] total=v+1;
always @(posedge clk) begin
 if(rst) begin u<=0; v<=0; flag<=0; end
 else begin
  u<=good; v<=total; flag<=good*100<total*cfg;
 end
end
endmodule
