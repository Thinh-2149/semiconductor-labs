module sensor_7(input wire clk,rst,mark,
    input wire [11:0] x, input wire [15:0] a,b,
    output reg signed [15:0] y,aux, output reg flag);
  reg [15:0] ticks;
  always @(posedge clk) begin
    if(rst) begin y<=0; aux<=0; flag<=0; ticks<=0; end
    else begin
      flag<=0;
      if(!aux) begin
        if(x>=2048) begin y<=ticks; aux<=1; flag<=1; end
        else if(ticks<32767) ticks<=ticks+1;
      end
    end
  end
endmodule
