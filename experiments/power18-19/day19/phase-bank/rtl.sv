module power_3(input wire clk,rst,clear,input wire [7:0] x,cfg,
  output reg [15:0] y,aux, output reg flag);
  reg [3:0] p;
wire [3:0] a=p-4,b=p-8,c=p-12;
wire [3:0] gates={c<cfg,b<cfg,a<cfg,p<cfg};
  always @(posedge clk) begin
    if(rst) begin y<=0; aux<=0; flag<=0; p<=0; end
    else begin
      p<=p+1; y<=gates; aux<=p; flag<=|(gates & (gates-1));
    end
  end
endmodule
