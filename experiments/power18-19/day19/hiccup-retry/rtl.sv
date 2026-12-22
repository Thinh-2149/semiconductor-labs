module power_9(input wire clk,rst,clear,input wire [7:0] x,cfg,
  output reg [15:0] y,aux, output reg flag);
  
  always @(posedge clk) begin
    if(rst) begin y<=1; aux<=0; flag<=0;  end
    else begin
      flag<=0;
      if(aux!=0) begin aux<=aux-1; y<=0; end
      else if(!y) begin y<=1; flag<=1; end
      else if(x>180) begin aux<=cfg-1; y<=0; end
    end
  end
endmodule
