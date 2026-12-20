module sensor_2(input wire clk,rst,mark,
    input wire [11:0] x, input wire [15:0] a,b,
    output reg signed [15:0] y,aux, output reg flag);
  
  always @(posedge clk) begin
    if(rst) begin y<=0; aux<=0; flag<=0;  end
    else begin
      if (x<a) begin
        if(aux<3) aux<=aux+1;
        y<=aux>=2; flag<=aux==2;
      end else begin y<=0; aux<=0; flag<=0; end
    end
  end
endmodule
