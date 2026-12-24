module tb;
reg [7:0] a,b,c,d,e,f,g,h,i,gain,gold;
wire [7:0] y;
adaptive_threshold dut(.*);
integer fd,out,n,read_n;
initial begin
  fd=$fopen("vectors.txt","r");
  out=$fopen("actual.txt","w");
  for(n=0;n<9984;n=n+1) begin
    read_n=$fscanf(fd,"%d %d %d %d %d %d %d %d %d %d %d",a,b,c,d,e,f,g,h,i,gain,gold);
    #1;
    if(read_n!=11 || y!==gold) $fatal(1,"vector %d expected %d got %d",n,gold,y);
    $fdisplay(out,"%d",y);
  end
  $display("PASS %d vectors",n);
  $finish;
end
endmodule
