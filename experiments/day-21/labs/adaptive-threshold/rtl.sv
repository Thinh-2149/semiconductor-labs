module adaptive_threshold(input wire [7:0] a,b,c,d,e,f,g,h,i,gain, output wire [7:0] y);
wire [11:0] sum=a+b+c+d+e+f+g+h+i;
assign y=9*e>sum+45 ? 255 : 0;
endmodule
