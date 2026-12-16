module kogge_stone (
  input wire [3:0] a, b,
  input wire [2:0] op,
  output reg [3:0] y,
  output wire carry, overflow, zero
);
  wire sub = op == 3'd1;
  wire [3:0] operand = b ^ {4{sub}};
  wire [3:0] p = a ^ operand;
  wire [3:0] g = a & operand;
  wire p_1_1 = p[1] & p[0];
  wire g_1_1 = g[1] | (p[1] & g[0]);
  wire p_1_2 = p[2] & p[1];
  wire g_1_2 = g[2] | (p[2] & g[1]);
  wire p_1_3 = p[3] & p[2];
  wire g_1_3 = g[3] | (p[3] & g[2]);
  wire p_2_2 = p_1_2 & p[0];
  wire g_2_2 = g_1_2 | (p_1_2 & g[0]);
  wire p_2_3 = p_1_3 & p_1_1;
  wire g_2_3 = g_1_3 | (p_1_3 & g_1_1);
  wire c1 = g[0] | (p[0] & sub);
  wire c2 = g_1_1 | (p_1_1 & sub);
  wire c3 = g_2_2 | (p_2_2 & sub);
  wire c4 = g_2_3 | (p_2_3 & sub);
  wire [3:0] arithmetic = {p[3] ^ c3, p[2] ^ c2, p[1] ^ c1, p[0] ^ sub};
  wire arithmetic_carry = c4;
  always @* begin
    case (op)
      0, 1: y = arithmetic;
      2: y = a & b;
      3: y = a | b;
      4: y = a ^ b;
      5: y = ~a;
      6: y = a << 1;
      7: y = a >> 1;
    endcase
  end
  assign carry = op < 2 && arithmetic_carry;
  assign overflow = op < 2 && (a[3] != y[3]) &&
                    (a[3] == operand[3]);
  assign zero = y == 0;
endmodule
