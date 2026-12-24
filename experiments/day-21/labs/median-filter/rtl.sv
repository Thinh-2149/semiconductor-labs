module median_filter(input wire [7:0] a,b,c,d,e,f,g,h,i,gain, output wire [7:0] y);
reg [7:0] v [0:4];
reg [7:0] tmp;
integer j,k;
always @* begin
  v[0]=b; v[1]=d; v[2]=e; v[3]=f; v[4]=h; tmp=0;
  for(j=0;j<4;j=j+1)
    for(k=0;k<4-j;k=k+1)
      if(v[k]>v[k+1]) begin tmp=v[k]; v[k]=v[k+1]; v[k+1]=tmp; end
end
assign y=v[2];
endmodule
