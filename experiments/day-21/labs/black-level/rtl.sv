module black_level(input wire [7:0] a,b,c,d,e,f,g,h,i,gain, output wire [7:0] y);
assign y=e>38 ? e-38 : 0;
endmodule
