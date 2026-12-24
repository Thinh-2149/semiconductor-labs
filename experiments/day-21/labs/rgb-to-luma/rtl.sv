module rgb_to_luma(input wire [7:0] a,b,c,d,e,f,g,h,i,gain, output wire [7:0] y);
wire [15:0] mix=d*77+e*150+f*29+128;
assign y=mix[15:8];
endmodule
