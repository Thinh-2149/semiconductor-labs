module carry_skip (
  input wire [7:0] a, b,
  input wire [2:0] op,
  output reg [7:0] y,
  output wire carry, overflow, zero
);
  wire sub = op == 3'd1;
  wire [7:0] operand = b ^ {8{sub}};
  wire [7:0] p = a ^ operand;
  wire [7:0] g = a & operand;
  wire r1 = g[0] | (p[0] & sub);
  wire r2 = g[1] | (p[1] & r1);
  wire c2 = (p[1] & p[0]) ? sub : r2;
  wire r3 = g[2] | (p[2] & c2);
  wire r4 = g[3] | (p[3] & r3);
  wire c4 = (p[3] & p[2]) ? c2 : r4;
  wire r5 = g[4] | (p[4] & c4);
  wire r6 = g[5] | (p[5] & r5);
  wire c6 = (p[5] & p[4]) ? c4 : r6;
  wire r7 = g[6] | (p[6] & c6);
  wire r8 = g[7] | (p[7] & r7);
  wire c8 = (p[7] & p[6]) ? c6 : r8;
  wire [7:0] arithmetic = {p[7] ^ r7, p[6] ^ c6, p[5] ^ r5, p[4] ^ c4, p[3] ^ r3, p[2] ^ c2, p[1] ^ r1, p[0] ^ sub};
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

module carry_select (
  input wire [7:0] a, b,
  input wire [2:0] op,
  output reg [7:0] y,
  output wire carry, overflow, zero
);
  wire sub = op == 3'd1;
  wire [7:0] operand = b ^ {8{sub}};
  wire [7:0] p = a ^ operand;
  wire [7:0] g = a & operand;
  wire zero_c1 = g[0];
  wire zero_c2 = g[1] | (p[1] & zero_c1);
  wire one_c1 = g[0] | p[0];
  wire one_c2 = g[1] | (p[1] & one_c1);
  wire c1 = sub ? one_c1 : zero_c1;
  wire c2 = sub ? one_c2 : zero_c2;
  wire zero_c3 = g[2];
  wire zero_c4 = g[3] | (p[3] & zero_c3);
  wire one_c3 = g[2] | p[2];
  wire one_c4 = g[3] | (p[3] & one_c3);
  wire c3 = c2 ? one_c3 : zero_c3;
  wire c4 = c2 ? one_c4 : zero_c4;
  wire zero_c5 = g[4];
  wire zero_c6 = g[5] | (p[5] & zero_c5);
  wire one_c5 = g[4] | p[4];
  wire one_c6 = g[5] | (p[5] & one_c5);
  wire c5 = c4 ? one_c5 : zero_c5;
  wire c6 = c4 ? one_c6 : zero_c6;
  wire zero_c7 = g[6];
  wire zero_c8 = g[7] | (p[7] & zero_c7);
  wire one_c7 = g[6] | p[6];
  wire one_c8 = g[7] | (p[7] & one_c7);
  wire c7 = c6 ? one_c7 : zero_c7;
  wire c8 = c6 ? one_c8 : zero_c8;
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

module sklansky (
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
  wire p_1_3 = p[3] & p[2];
  wire g_1_3 = g[3] | (p[3] & g[2]);
  wire p_1_5 = p[5] & p[4];
  wire g_1_5 = g[5] | (p[5] & g[4]);
  wire p_1_7 = p[7] & p[6];
  wire g_1_7 = g[7] | (p[7] & g[6]);
  wire p_2_2 = p[2] & p_1_1;
  wire g_2_2 = g[2] | (p[2] & g_1_1);
  wire p_2_3 = p_1_3 & p_1_1;
  wire g_2_3 = g_1_3 | (p_1_3 & g_1_1);
  wire p_2_6 = p[6] & p_1_5;
  wire g_2_6 = g[6] | (p[6] & g_1_5);
  wire p_2_7 = p_1_7 & p_1_5;
  wire g_2_7 = g_1_7 | (p_1_7 & g_1_5);
  wire p_4_4 = p[4] & p_2_3;
  wire g_4_4 = g[4] | (p[4] & g_2_3);
  wire p_4_5 = p_1_5 & p_2_3;
  wire g_4_5 = g_1_5 | (p_1_5 & g_2_3);
  wire p_4_6 = p_2_6 & p_2_3;
  wire g_4_6 = g_2_6 | (p_2_6 & g_2_3);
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

module carry_increment (
  input wire [7:0] a, b,
  input wire [2:0] op,
  output reg [7:0] y,
  output wire carry, overflow, zero
);
  wire sub = op == 3'd1;
  wire [7:0] operand = b ^ {8{sub}};
  wire [7:0] p = a ^ operand;
  wire [7:0] g = a & operand;
  wire zero_c1 = g[0];
  wire zero_c2 = g[1] | (p[1] & zero_c1);
  wire base_s0 = p[0];
  wire base_s1 = p[1] ^ zero_c1;
  wire c1 = zero_c1 | (base_s0 & sub);
  wire c2 = zero_c2 | (base_s1 & base_s0 & sub);
  wire zero_c3 = g[2];
  wire zero_c4 = g[3] | (p[3] & zero_c3);
  wire base_s2 = p[2];
  wire base_s3 = p[3] ^ zero_c3;
  wire c3 = zero_c3 | (base_s2 & c2);
  wire c4 = zero_c4 | (base_s3 & base_s2 & c2);
  wire zero_c5 = g[4];
  wire zero_c6 = g[5] | (p[5] & zero_c5);
  wire base_s4 = p[4];
  wire base_s5 = p[5] ^ zero_c5;
  wire c5 = zero_c5 | (base_s4 & c4);
  wire c6 = zero_c6 | (base_s5 & base_s4 & c4);
  wire zero_c7 = g[6];
  wire zero_c8 = g[7] | (p[7] & zero_c7);
  wire base_s6 = p[6];
  wire base_s7 = p[7] ^ zero_c7;
  wire c7 = zero_c7 | (base_s6 & c6);
  wire c8 = zero_c8 | (base_s7 & base_s6 & c6);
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
module proof_0 (input [7:0] a,b, input [2:0] op,
    output ok_add, ok_sub, ok_logic, ok_flags);
  wire [7:0] y;
  wire carry, overflow, zero;
  carry_skip dut (a,b,op,y,carry,overflow,zero);
  wire [8:0] add = {1'b0,a} + {1'b0,b};
  wire [7:0] diff = a - b;
  wire signed [8:0] left = {a[7],a};
  wire signed [8:0] right = {b[7],b};
  wire signed [8:0] exact = op == 0 ? left + right : left - right;
  wire expected_overflow = op < 2 && ((exact > 9'sd127) ||
      (exact < -9'sd128));
  reg [7:0] expected;
  always @* case (op)
    0: expected = add[7:0];
    1: expected = diff;
    2: expected = a & b;
    3: expected = a | b;
    4: expected = a ^ b;
    5: expected = ~a;
    6: expected = {a[6:0],1'b0};
    7: expected = {1'b0,a[7:1]};
  endcase
  assign ok_add = op != 0 || {carry,y} == add;
  assign ok_sub = op != 1 || (y == diff && carry == (a >= b));
  assign ok_logic = op < 2 || (y == expected && !carry);
  assign ok_flags = (zero == (expected == 0)) && (overflow == expected_overflow);
endmodule

module proof_1 (input [7:0] a,b, input [2:0] op,
    output ok_add, ok_sub, ok_logic, ok_flags);
  wire [7:0] y;
  wire carry, overflow, zero;
  carry_select dut (a,b,op,y,carry,overflow,zero);
  wire [8:0] add = {1'b0,a} + {1'b0,b};
  wire [7:0] diff = a - b;
  wire signed [8:0] left = {a[7],a};
  wire signed [8:0] right = {b[7],b};
  wire signed [8:0] exact = op == 0 ? left + right : left - right;
  wire expected_overflow = op < 2 && ((exact > 9'sd127) ||
      (exact < -9'sd128));
  reg [7:0] expected;
  always @* case (op)
    0: expected = add[7:0];
    1: expected = diff;
    2: expected = a & b;
    3: expected = a | b;
    4: expected = a ^ b;
    5: expected = ~a;
    6: expected = {a[6:0],1'b0};
    7: expected = {1'b0,a[7:1]};
  endcase
  assign ok_add = op != 0 || {carry,y} == add;
  assign ok_sub = op != 1 || (y == diff && carry == (a >= b));
  assign ok_logic = op < 2 || (y == expected && !carry);
  assign ok_flags = (zero == (expected == 0)) && (overflow == expected_overflow);
endmodule

module proof_2 (input [7:0] a,b, input [2:0] op,
    output ok_add, ok_sub, ok_logic, ok_flags);
  wire [7:0] y;
  wire carry, overflow, zero;
  kogge_stone dut (a,b,op,y,carry,overflow,zero);
  wire [8:0] add = {1'b0,a} + {1'b0,b};
  wire [7:0] diff = a - b;
  wire signed [8:0] left = {a[7],a};
  wire signed [8:0] right = {b[7],b};
  wire signed [8:0] exact = op == 0 ? left + right : left - right;
  wire expected_overflow = op < 2 && ((exact > 9'sd127) ||
      (exact < -9'sd128));
  reg [7:0] expected;
  always @* case (op)
    0: expected = add[7:0];
    1: expected = diff;
    2: expected = a & b;
    3: expected = a | b;
    4: expected = a ^ b;
    5: expected = ~a;
    6: expected = {a[6:0],1'b0};
    7: expected = {1'b0,a[7:1]};
  endcase
  assign ok_add = op != 0 || {carry,y} == add;
  assign ok_sub = op != 1 || (y == diff && carry == (a >= b));
  assign ok_logic = op < 2 || (y == expected && !carry);
  assign ok_flags = (zero == (expected == 0)) && (overflow == expected_overflow);
endmodule

module proof_3 (input [7:0] a,b, input [2:0] op,
    output ok_add, ok_sub, ok_logic, ok_flags);
  wire [7:0] y;
  wire carry, overflow, zero;
  sklansky dut (a,b,op,y,carry,overflow,zero);
  wire [8:0] add = {1'b0,a} + {1'b0,b};
  wire [7:0] diff = a - b;
  wire signed [8:0] left = {a[7],a};
  wire signed [8:0] right = {b[7],b};
  wire signed [8:0] exact = op == 0 ? left + right : left - right;
  wire expected_overflow = op < 2 && ((exact > 9'sd127) ||
      (exact < -9'sd128));
  reg [7:0] expected;
  always @* case (op)
    0: expected = add[7:0];
    1: expected = diff;
    2: expected = a & b;
    3: expected = a | b;
    4: expected = a ^ b;
    5: expected = ~a;
    6: expected = {a[6:0],1'b0};
    7: expected = {1'b0,a[7:1]};
  endcase
  assign ok_add = op != 0 || {carry,y} == add;
  assign ok_sub = op != 1 || (y == diff && carry == (a >= b));
  assign ok_logic = op < 2 || (y == expected && !carry);
  assign ok_flags = (zero == (expected == 0)) && (overflow == expected_overflow);
endmodule

module proof_4 (input [7:0] a,b, input [2:0] op,
    output ok_add, ok_sub, ok_logic, ok_flags);
  wire [7:0] y;
  wire carry, overflow, zero;
  sparse_prefix dut (a,b,op,y,carry,overflow,zero);
  wire [8:0] add = {1'b0,a} + {1'b0,b};
  wire [7:0] diff = a - b;
  wire signed [8:0] left = {a[7],a};
  wire signed [8:0] right = {b[7],b};
  wire signed [8:0] exact = op == 0 ? left + right : left - right;
  wire expected_overflow = op < 2 && ((exact > 9'sd127) ||
      (exact < -9'sd128));
  reg [7:0] expected;
  always @* case (op)
    0: expected = add[7:0];
    1: expected = diff;
    2: expected = a & b;
    3: expected = a | b;
    4: expected = a ^ b;
    5: expected = ~a;
    6: expected = {a[6:0],1'b0};
    7: expected = {1'b0,a[7:1]};
  endcase
  assign ok_add = op != 0 || {carry,y} == add;
  assign ok_sub = op != 1 || (y == diff && carry == (a >= b));
  assign ok_logic = op < 2 || (y == expected && !carry);
  assign ok_flags = (zero == (expected == 0)) && (overflow == expected_overflow);
endmodule

module proof_5 (input [7:0] a,b, input [2:0] op,
    output ok_add, ok_sub, ok_logic, ok_flags);
  wire [7:0] y;
  wire carry, overflow, zero;
  carry_increment dut (a,b,op,y,carry,overflow,zero);
  wire [8:0] add = {1'b0,a} + {1'b0,b};
  wire [7:0] diff = a - b;
  wire signed [8:0] left = {a[7],a};
  wire signed [8:0] right = {b[7],b};
  wire signed [8:0] exact = op == 0 ? left + right : left - right;
  wire expected_overflow = op < 2 && ((exact > 9'sd127) ||
      (exact < -9'sd128));
  reg [7:0] expected;
  always @* case (op)
    0: expected = add[7:0];
    1: expected = diff;
    2: expected = a & b;
    3: expected = a | b;
    4: expected = a ^ b;
    5: expected = ~a;
    6: expected = {a[6:0],1'b0};
    7: expected = {1'b0,a[7:1]};
  endcase
  assign ok_add = op != 0 || {carry,y} == add;
  assign ok_sub = op != 1 || (y == diff && carry == (a >= b));
  assign ok_logic = op < 2 || (y == expected && !carry);
  assign ok_flags = (zero == (expected == 0)) && (overflow == expected_overflow);
endmodule
