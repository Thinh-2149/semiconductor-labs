module edge_mask(input wire clk,rst,bad, input wire [3:0] x,y,
 input wire [7:0] sample,ring,cfg, output reg [9:0] u,v, output reg flag);
wire [4:0] dx=x<8 ? 15-2*x : 2*x-15;
wire [4:0] dy=y<8 ? 15-2*y : 2*y-15;
wire [9:0] d=dx*dx+dy*dy;
wire [9:0] lim=cfg*cfg;
always @(posedge clk) begin
 if(rst) begin u<=0; v<=0; flag<=0; end
 else begin
  u<=d; v<=lim; flag<=d<=lim;
 end
end
endmodule
