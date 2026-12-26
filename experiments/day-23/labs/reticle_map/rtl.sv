module reticle_map(input wire clk,rst,bad, input wire [3:0] x,y,
 input wire [7:0] sample,ring,cfg, output reg [9:0] u,v, output reg flag);

always @(posedge clk) begin
 if(rst) begin u<=0; v<=0; flag<=0; end
 else begin
  case(cfg)
2: begin u<={y[3:1],x[3:1]}; v<={y[0],x[0]}; flag<=!(x[0]|y[0]); end
4: begin u<={y[3:2],x[3:2]}; v<={y[1:0],x[1:0]}; flag<=!(|x[1:0] || |y[1:0]); end
default: begin u<={y[3],x[3]}; v<={y[2:0],x[2:0]}; flag<=!(|x[2:0] || |y[2:0]); end
endcase
 end
end
endmodule
