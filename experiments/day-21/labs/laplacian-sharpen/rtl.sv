module laplacian_sharpen(input wire [7:0] a,b,c,d,e,f,g,h,i,gain, output wire [7:0] y);
wire [10:0] pos=5*e, neg=b+d+f+h;
assign y=pos<neg ? 0 : pos>neg+255 ? 255 : pos-neg;
endmodule
