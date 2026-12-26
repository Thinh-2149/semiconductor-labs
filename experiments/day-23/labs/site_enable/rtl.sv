module site_enable(input wire clk,rst,bad, input wire [3:0] x,y,
 input wire [7:0] sample,ring,cfg, output reg [9:0] u,v, output reg flag);
function valid;
input [4:0] a;
input [3:0] b;
integer dx,dy;
begin dx=a*2-15; dy=b*2-15; valid=(a<16 && dx*dx+dy*dy<=225); end
endfunction
wire [3:0] mask;
genvar k;
generate for(k=0;k<4;k=k+1) begin: head
assign mask[k]=(k<cfg) && valid({1'b0,x}+k,y);
end endgenerate
wire [2:0] count=mask[0]+mask[1]+mask[2]+mask[3];
always @(posedge clk) begin
 if(rst) begin u<=0; v<=0; flag<=0; end
 else begin
  u<=mask; v<=count; flag<=count==cfg;
 end
end
endmodule
