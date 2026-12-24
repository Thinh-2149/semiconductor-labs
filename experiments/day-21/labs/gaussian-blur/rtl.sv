module gaussian_blur(input wire [7:0] a,b,c,d,e,f,g,h,i,gain, output wire [7:0] y);
wire [11:0] sum=a+c+g+i+2*(b+d+f+h)+4*e+8;
assign y=sum[11:4];
endmodule
