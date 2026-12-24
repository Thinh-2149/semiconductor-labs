module shading_correction(input wire [7:0] a,b,c,d,e,f,g,h,i,gain, output wire [7:0] y);
wire [15:0] scaled=e*gain+64;
assign y=scaled>=32768 ? 255 : scaled[14:7];
endmodule
