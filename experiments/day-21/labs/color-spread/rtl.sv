module color_spread(input wire [7:0] a,b,c,d,e,f,g,h,i,gain, output wire [7:0] y);
wire [7:0] hi=d>e ? d:e, lo=d<e ? d:e;
assign y=(hi>f ? hi:f)-(lo<f ? lo:f);
endmodule
