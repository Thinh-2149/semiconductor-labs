module power_6(input wire clk,rst,clear,input wire [7:0] x,cfg,
  output reg [15:0] y,aux, output reg flag);
  
  always @(posedge clk) begin
    if(rst) begin y<=1; aux<=0; flag<=0;  end
    else begin
      if(x<150) begin aux<=0; y<=1; flag<=0; end
      else begin if(aux<cfg) aux<=aux+1; y<=aux+1<cfg; flag<=aux==cfg-1; end
    end
  end
endmodule
