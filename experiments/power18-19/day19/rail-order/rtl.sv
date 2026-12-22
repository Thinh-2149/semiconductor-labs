module power_7(input wire clk,rst,clear,input wire [7:0] x,cfg,
  output reg [15:0] y,aux, output reg flag);
  
  always @(posedge clk) begin
    if(rst) begin y<=0; aux<=0; flag<=0;  end
    else begin
      if(!x) begin y<=0; aux<=0; flag<=0; end
      else if(y==0) begin y<=1; aux<=0; end
      else if(y!=7) begin
       if(aux==cfg-1) begin aux<=0; y<=(y<<1)|1; flag<=y==3; end
       else aux<=aux+1;
      end
    end
  end
endmodule
