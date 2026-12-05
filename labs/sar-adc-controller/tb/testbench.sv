`timescale 1ns/1ps
module testbench;
  logic clk=0, reset=1;
  logic start=0; logic [7:0] level; wire [7:0] trial,result; wire busy,done; wire comparator_high=(level>=trial);
  sar_adc_controller dut(.*);
  task tick;
    begin #2; clk=1; #2; clk=0; #2; end
  endtask
  initial begin
    $dumpfile("build/trace.vcd");
    $dumpvars(0,testbench);
    tick;
    reset=0;
    for(integer n=0;n<256;n++) begin
 level=n; start=1; tick; start=0; #1;
 for(integer k=1;k<=8;k++) begin
   if(n==173) $display("ROW %0d %0d %b",k,trial,comparator_high);
   tick;
 end
 if(!done || result!==level) $fatal;
end
    tick; if(busy!==0 || done!==0) $fatal(1,"Completion flag must be a pulse");
    $display("CHECK_OK");
    $finish;
  end
endmodule
