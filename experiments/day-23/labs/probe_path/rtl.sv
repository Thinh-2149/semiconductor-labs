module probe_path(input wire clk,rst,bad, input wire [3:0] x,y,
 input wire [7:0] sample,ring,cfg, output reg [9:0] u,v, output reg flag);
wire [3:0] col=y[0] ? ~x : x;
always @(posedge clk) begin
 if(rst) begin u<=0; v<=0; flag<=0; end
 else begin
  u<=cfg==1 ? y : cfg==2 ? (15-col) : col; v<=cfg==1 ? col : y; flag<=x==15;
 end
end
endmodule
