module sar_adc_controller(
  input logic clk, reset, start, comparator_high,
  output logic [7:0] trial, result, output logic busy, done
);
  logic [7:0] accepted, bit_mask;
  assign trial = busy ? (accepted | bit_mask) : result;
  always_ff @(posedge clk) begin
    done<=0;
    if(reset) begin accepted<=0; bit_mask<=0; result<=0; busy<=0; end
    else if(start && !busy) begin accepted<=0; bit_mask<=128; busy<=1; end
    else if(busy) begin
      if(comparator_high) accepted<=trial;
      bit_mask<=bit_mask>>1;
      if(bit_mask==1) begin result<=comparator_high ? trial : accepted; busy<=0; done<=1; end
    end
  end
endmodule
