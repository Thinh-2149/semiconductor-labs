module sparse_prefix (
  input wire [7:0] a, b,
  input wire [2:0] op,
  output reg [7:0] y,
  output wire carry, overflow, zero
);
  wire sub = op == 3'd1;
  wire [7:0] operand = b ^ {8{sub}};
  wire [7:0] p = a ^ operand;
  wire [7:0] g = a & operand;
  wire pair_p0 = p[1] & p[0];
  wire pair_p2 = p[3] & p[2];
  wire pair_p4 = p[5] & p[4];
  wire pair_p6 = p[7] & p[6];
  wire pair_g0 = g[1] | (p[1] & g[0]);
  wire pair_g2 = g[3] | (p[3] & g[2]);
  wire pair_g4 = g[5] | (p[5] & g[4]);
  wire pair_g6 = g[7] | (p[7] & g[6]);
  wire p_1_1 = pair_p2 & pair_p0;
  wire g_1_1 = pair_g2 | (pair_p2 & pair_g0);
  wire p_1_2 = pair_p4 & pair_p2;
  wire g_1_2 = pair_g4 | (pair_p4 & pair_g2);
  wire p_1_3 = pair_p6 & pair_p4;
  wire g_1_3 = pair_g6 | (pair_p6 & pair_g4);
  wire p_2_2 = p_1_2 & pair_p0;
  wire g_2_2 = g_1_2 | (p_1_2 & pair_g0);
  wire p_2_3 = p_1_3 & p_1_1;
  wire g_2_3 = g_1_3 | (p_1_3 & g_1_1);
  wire c1 = g[0] | (p[0] & sub);
  wire c2 = pair_g0 | (pair_p0 & sub);
  wire c3 = g[2] | (p[2] & c2);
  wire c4 = g_1_1 | (p_1_1 & sub);
  wire c5 = g[4] | (p[4] & c4);
  wire c6 = g_2_2 | (p_2_2 & sub);
  wire c7 = g[6] | (p[6] & c6);
  wire c8 = g_2_3 | (p_2_3 & sub);
  wire [7:0] arithmetic = {p[7] ^ c7, p[6] ^ c6, p[5] ^ c5, p[4] ^ c4, p[3] ^ c3, p[2] ^ c2, p[1] ^ c1, p[0] ^ sub};
  wire arithmetic_carry = c8;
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
  assign overflow = op < 2 && (a[7] != y[7]) &&
                    (a[7] == operand[7]);
  assign zero = y == 0;
endmodule
