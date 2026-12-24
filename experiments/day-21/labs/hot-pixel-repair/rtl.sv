module hot_pixel_repair(input wire [7:0] a,b,c,d,e,f,g,h,i,gain, output wire [7:0] y);
wire [9:0] sum=b+d+f+h+2;
assign y=(e>b+48 && e>d+48 && e>f+48 && e>h+48) ? sum[9:2] : e;
endmodule
