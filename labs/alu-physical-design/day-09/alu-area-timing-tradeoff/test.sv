`timescale 1ns/1ps
module tb;
reg clk=0, reset=0;
reg [7:0] x=0,y=0,z=0;
wire [7:0] a,b,c;
reg [48:0] fixture [0:2063];
reg first;
reg [7:0] ea,eb,ec;
integer i, group=-1, cycle;
lab dut(clk,reset,x,y,z,a,b,c);
task tick;
  begin #5;clk=1;#5;clk=0;#1;end
endtask
initial begin
  $dumpfile("trace.vcd");
  $dumpvars(0,tb);
  $readmemh("fixture.hex",fixture);
  for(i=0;i<2064;i=i+1) begin
    {first,x,y,z,ea,eb,ec}=fixture[i];
    if(first) begin group=group+1;cycle=0;reset=1;tick();reset=0;end
    tick();
    if({a,b,c}!=={ea,eb,ec})
      $fatal(1,"scenario %0d sample %0d observed %h %h %h expected %h %h %h",group,cycle,a,b,c,ea,eb,ec);
    $display("ROW %0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d",group,cycle,x,y,z,a,b,c);
    cycle=cycle+1;
  end
  $display("PASS alu-area-timing-tradeoff: 2064 vectors");
  $finish;
end
endmodule
