module lab(input wire clk, reset, input wire [7:0] x,y,z, output wire [7:0] a,b,c);
reg [3:0] left,right;
reg [2:0] op;
reg [3:0] result;
reg [3:0] current;
wire sub=op==1;
wire [3:0] operand=right^{4{sub}};

wire [3:0] p=left^operand, g=left&operand;
wire [3:0] carry;
assign carry[0]=sub;
assign carry[1]=g[0]|(p[0]&sub);
assign carry[2]=g[1]|(p[1]&g[0])|(p[1]&p[0]&sub);
assign carry[3]=g[2]|(p[2]&g[1])|(p[2]&p[1]&g[0])|(p[2]&p[1]&p[0]&sub);
wire [3:0] arithmetic=p^carry;

always @* case(op)
  0,1: current=arithmetic;
  2: current=left&right;
  3: current=left|right;
  4: current=left^right;
  5: current=~left;
  6: current=left<<1;
  default: current=left>>1;
endcase
always @(posedge clk) begin
  if(reset) begin left<=0;right<=0;op<=0;result<=0;end
  else begin left<=x[3:0]; right<=y[3:0]; op<=z[2:0]; result<=current; end
end
assign a={4'b0,result}; assign b={4'b0,current}; assign c={5'b0,op};
endmodule
