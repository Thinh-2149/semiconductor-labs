module sobel_edges(input wire [7:0] a,b,c,d,e,f,g,h,i,gain, output wire [7:0] y);
wire [9:0] l=a+2*d+g, r=c+2*f+i, t=a+2*b+c, u=g+2*h+i;
wire [10:0] mag=(l>r ? l-r:r-l)+(t>u ? t-u:u-t);
assign y=mag>255 ? 255 : mag;
endmodule
