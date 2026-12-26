module row_burst(input wire clk,rst,bad, input wire [3:0] x,y,
 input wire [7:0] sample,ring,cfg, output reg [9:0] u,v, output reg flag);
wire [9:0] streak=!bad ? 0 : x==0 ? 1 : u+1;
always @(posedge clk) begin
 if(rst) begin u<=0; v<=0; flag<=0; end
 else begin
  u<=streak; v<=x==0 || streak>v ? streak : v; flag<=streak>=cfg;
 end
end
endmodule
