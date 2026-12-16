module kogge_stone (
  input wire [7:0] a, b,
  input wire [2:0] op,
  output reg [7:0] y,
  output wire carry, overflow, zero
);
  wire sub = op == 3'd1;
  wire [7:0] operand = b ^ {8{sub}};
  wire [7:0] p = a ^ operand;
  wire [7:0] g = a & operand;
  wire p_1_1 = p[1] & p[0];
  wire g_1_1 = g[1] | (p[1] & g[0]);
  wire p_1_2 = p[2] & p[1];
  wire g_1_2 = g[2] | (p[2] & g[1]);
  wire p_1_3 = p[3] & p[2];
  wire g_1_3 = g[3] | (p[3] & g[2]);
  wire p_1_4 = p[4] & p[3];
  wire g_1_4 = g[4] | (p[4] & g[3]);
  wire p_1_5 = p[5] & p[4];
  wire g_1_5 = g[5] | (p[5] & g[4]);
  wire p_1_6 = p[6] & p[5];
  wire g_1_6 = g[6] | (p[6] & g[5]);
  wire p_1_7 = p[7] & p[6];
  wire g_1_7 = g[7] | (p[7] & g[6]);
  wire p_2_2 = p_1_2 & p[0];
  wire g_2_2 = g_1_2 | (p_1_2 & g[0]);
  wire p_2_3 = p_1_3 & p_1_1;
  wire g_2_3 = g_1_3 | (p_1_3 & g_1_1);
  wire p_2_4 = p_1_4 & p_1_2;
  wire g_2_4 = g_1_4 | (p_1_4 & g_1_2);
  wire p_2_5 = p_1_5 & p_1_3;
  wire g_2_5 = g_1_5 | (p_1_5 & g_1_3);
  wire p_2_6 = p_1_6 & p_1_4;
  wire g_2_6 = g_1_6 | (p_1_6 & g_1_4);
  wire p_2_7 = p_1_7 & p_1_5;
  wire g_2_7 = g_1_7 | (p_1_7 & g_1_5);
  wire p_4_4 = p_2_4 & p[0];
  wire g_4_4 = g_2_4 | (p_2_4 & g[0]);
  wire p_4_5 = p_2_5 & p_1_1;
  wire g_4_5 = g_2_5 | (p_2_5 & g_1_1);
  wire p_4_6 = p_2_6 & p_2_2;
  wire g_4_6 = g_2_6 | (p_2_6 & g_2_2);
  wire p_4_7 = p_2_7 & p_2_3;
  wire g_4_7 = g_2_7 | (p_2_7 & g_2_3);
  wire c1 = g[0] | (p[0] & sub);
  wire c2 = g_1_1 | (p_1_1 & sub);
  wire c3 = g_2_2 | (p_2_2 & sub);
  wire c4 = g_2_3 | (p_2_3 & sub);
  wire c5 = g_4_4 | (p_4_4 & sub);
  wire c6 = g_4_5 | (p_4_5 & sub);
  wire c7 = g_4_6 | (p_4_6 & sub);
  wire c8 = g_4_7 | (p_4_7 & sub);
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
