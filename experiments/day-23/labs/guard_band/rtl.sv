module guard_band(input wire clk,rst,bad, input wire [3:0] x,y,
 input wire [7:0] sample,ring,cfg, output reg [9:0] u,v, output reg flag);
wire inside_spec=sample>=80 && sample<=160;
wire clear_spec=sample>=80+cfg && sample<=160-cfg;
always @(posedge clk) begin
 if(rst) begin u<=0; v<=0; flag<=0; end
 else begin
  u<=sample; v<=clear_spec ? 0 : inside_spec ? 1 : 2; flag<=inside_spec && !clear_spec;
 end
end
endmodule
