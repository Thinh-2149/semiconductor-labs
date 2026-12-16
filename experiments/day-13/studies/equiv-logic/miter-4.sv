module carry_skip (
  input wire [3:0] a, b,
  input wire [2:0] op,
  output reg [3:0] y,
  output wire carry, overflow, zero
);
  wire sub = op == 3'd1;
  wire [3:0] operand = b ^ {4{sub}};
  wire [3:0] p = a ^ operand;
  wire [3:0] g = a & operand;
  wire r1 = g[0] | (p[0] & sub);
  wire r2 = g[1] | (p[1] & r1);
  wire c2 = (p[1] & p[0]) ? sub : r2;
  wire r3 = g[2] | (p[2] & c2);
  wire r4 = g[3] | (p[3] & r3);
  wire c4 = (p[3] & p[2]) ? c2 : r4;
  wire [3:0] arithmetic = {p[3] ^ r3, p[2] ^ c2, p[1] ^ r1, p[0] ^ sub};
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

module carry_select (
  input wire [3:0] a, b,
  input wire [2:0] op,
  output reg [3:0] y,
  output wire carry, overflow, zero
);
  wire sub = op == 3'd1;
  wire [3:0] operand = b ^ {4{sub}};
  wire [3:0] p = a ^ operand;
  wire [3:0] g = a & operand;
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

module sklansky (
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
  wire p_1_3 = p[3] & p[2];
  wire g_1_3 = g[3] | (p[3] & g[2]);
  wire p_2_2 = p[2] & p_1_1;
  wire g_2_2 = g[2] | (p[2] & g_1_1);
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

module sparse_prefix (
  input wire [3:0] a, b,
  input wire [2:0] op,
  output reg [3:0] y,
  output wire carry, overflow, zero
);
  wire sub = op == 3'd1;
  wire [3:0] operand = b ^ {4{sub}};
  wire [3:0] p = a ^ operand;
  wire [3:0] g = a & operand;
  wire pair_p0 = p[1] & p[0];
  wire pair_p2 = p[3] & p[2];
  wire pair_g0 = g[1] | (p[1] & g[0]);
  wire pair_g2 = g[3] | (p[3] & g[2]);
  wire p_1_1 = pair_p2 & pair_p0;
  wire g_1_1 = pair_g2 | (pair_p2 & pair_g0);
  wire c1 = g[0] | (p[0] & sub);
  wire c2 = pair_g0 | (pair_p0 & sub);
  wire c3 = g[2] | (p[2] & c2);
  wire c4 = g_1_1 | (p_1_1 & sub);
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

module carry_increment (
  input wire [3:0] a, b,
  input wire [2:0] op,
  output reg [3:0] y,
  output wire carry, overflow, zero
);
  wire sub = op == 3'd1;
  wire [3:0] operand = b ^ {4{sub}};
  wire [3:0] p = a ^ operand;
  wire [3:0] g = a & operand;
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
module proof_0 (input [3:0] a,b, input [2:0] op,
    output ok_add, ok_sub, ok_logic, ok_flags);
  wire [3:0] y;
  wire carry, overflow, zero;
  carry_skip dut (a,b,op,y,carry,overflow,zero);
  wire [4:0] add = {1'b0,a} + {1'b0,b};
  wire [3:0] diff = a - b;
  wire signed [4:0] left = {a[3],a};
  wire signed [4:0] right = {b[3],b};
  wire signed [4:0] exact = op == 0 ? left + right : left - right;
  wire expected_overflow = op < 2 && ((exact > 5'sd7) ||
      (exact < -5'sd8));
  reg [3:0] expected;
  always @* case (op)
    0: expected = add[3:0];
    1: expected = diff;
    2: expected = a & b;
    3: expected = a | b;
    4: expected = a ^ b;
    5: expected = ~a;
    6: expected = {a[2:0],1'b0};
    7: expected = {1'b0,a[3:1]};
  endcase
  assign ok_add = op != 0 || {carry,y} == add;
  assign ok_sub = op != 1 || (y == diff && carry == (a >= b));
  assign ok_logic = op < 2 || (y == expected && !carry);
  assign ok_flags = (zero == (expected == 0)) && (overflow == expected_overflow);
endmodule

module proof_1 (input [3:0] a,b, input [2:0] op,
    output ok_add, ok_sub, ok_logic, ok_flags);
  wire [3:0] y;
  wire carry, overflow, zero;
  carry_select dut (a,b,op,y,carry,overflow,zero);
  wire [4:0] add = {1'b0,a} + {1'b0,b};
  wire [3:0] diff = a - b;
  wire signed [4:0] left = {a[3],a};
  wire signed [4:0] right = {b[3],b};
  wire signed [4:0] exact = op == 0 ? left + right : left - right;
  wire expected_overflow = op < 2 && ((exact > 5'sd7) ||
      (exact < -5'sd8));
  reg [3:0] expected;
  always @* case (op)
    0: expected = add[3:0];
    1: expected = diff;
    2: expected = a & b;
    3: expected = a | b;
    4: expected = a ^ b;
    5: expected = ~a;
    6: expected = {a[2:0],1'b0};
    7: expected = {1'b0,a[3:1]};
  endcase
  assign ok_add = op != 0 || {carry,y} == add;
  assign ok_sub = op != 1 || (y == diff && carry == (a >= b));
  assign ok_logic = op < 2 || (y == expected && !carry);
  assign ok_flags = (zero == (expected == 0)) && (overflow == expected_overflow);
endmodule

module proof_2 (input [3:0] a,b, input [2:0] op,
    output ok_add, ok_sub, ok_logic, ok_flags);
  wire [3:0] y;
  wire carry, overflow, zero;
  kogge_stone dut (a,b,op,y,carry,overflow,zero);
  wire [4:0] add = {1'b0,a} + {1'b0,b};
  wire [3:0] diff = a - b;
  wire signed [4:0] left = {a[3],a};
  wire signed [4:0] right = {b[3],b};
  wire signed [4:0] exact = op == 0 ? left + right : left - right;
  wire expected_overflow = op < 2 && ((exact > 5'sd7) ||
      (exact < -5'sd8));
  reg [3:0] expected;
  always @* case (op)
    0: expected = add[3:0];
    1: expected = diff;
    2: expected = a & b;
    3: expected = a | b;
    4: expected = a ^ b;
    5: expected = ~a;
    6: expected = {a[2:0],1'b0};
    7: expected = {1'b0,a[3:1]};
  endcase
  assign ok_add = op != 0 || {carry,y} == add;
  assign ok_sub = op != 1 || (y == diff && carry == (a >= b));
  assign ok_logic = op < 2 || (y == expected && !carry);
  assign ok_flags = (zero == (expected == 0)) && (overflow == expected_overflow);
endmodule

module proof_3 (input [3:0] a,b, input [2:0] op,
    output ok_add, ok_sub, ok_logic, ok_flags);
  wire [3:0] y;
  wire carry, overflow, zero;
  sklansky dut (a,b,op,y,carry,overflow,zero);
  wire [4:0] add = {1'b0,a} + {1'b0,b};
  wire [3:0] diff = a - b;
  wire signed [4:0] left = {a[3],a};
  wire signed [4:0] right = {b[3],b};
  wire signed [4:0] exact = op == 0 ? left + right : left - right;
  wire expected_overflow = op < 2 && ((exact > 5'sd7) ||
      (exact < -5'sd8));
  reg [3:0] expected;
  always @* case (op)
    0: expected = add[3:0];
    1: expected = diff;
    2: expected = a & b;
    3: expected = a | b;
    4: expected = a ^ b;
    5: expected = ~a;
    6: expected = {a[2:0],1'b0};
    7: expected = {1'b0,a[3:1]};
  endcase
  assign ok_add = op != 0 || {carry,y} == add;
  assign ok_sub = op != 1 || (y == diff && carry == (a >= b));
  assign ok_logic = op < 2 || (y == expected && !carry);
  assign ok_flags = (zero == (expected == 0)) && (overflow == expected_overflow);
endmodule

module proof_4 (input [3:0] a,b, input [2:0] op,
    output ok_add, ok_sub, ok_logic, ok_flags);
  wire [3:0] y;
  wire carry, overflow, zero;
  sparse_prefix dut (a,b,op,y,carry,overflow,zero);
  wire [4:0] add = {1'b0,a} + {1'b0,b};
  wire [3:0] diff = a - b;
  wire signed [4:0] left = {a[3],a};
  wire signed [4:0] right = {b[3],b};
  wire signed [4:0] exact = op == 0 ? left + right : left - right;
  wire expected_overflow = op < 2 && ((exact > 5'sd7) ||
      (exact < -5'sd8));
  reg [3:0] expected;
  always @* case (op)
    0: expected = add[3:0];
    1: expected = diff;
    2: expected = a & b;
    3: expected = a | b;
    4: expected = a ^ b;
    5: expected = ~a;
    6: expected = {a[2:0],1'b0};
    7: expected = {1'b0,a[3:1]};
  endcase
  assign ok_add = op != 0 || {carry,y} == add;
  assign ok_sub = op != 1 || (y == diff && carry == (a >= b));
  assign ok_logic = op < 2 || (y == expected && !carry);
  assign ok_flags = (zero == (expected == 0)) && (overflow == expected_overflow);
endmodule

module proof_5 (input [3:0] a,b, input [2:0] op,
    output ok_add, ok_sub, ok_logic, ok_flags);
  wire [3:0] y;
  wire carry, overflow, zero;
  carry_increment dut (a,b,op,y,carry,overflow,zero);
  wire [4:0] add = {1'b0,a} + {1'b0,b};
  wire [3:0] diff = a - b;
  wire signed [4:0] left = {a[3],a};
  wire signed [4:0] right = {b[3],b};
  wire signed [4:0] exact = op == 0 ? left + right : left - right;
  wire expected_overflow = op < 2 && ((exact > 5'sd7) ||
      (exact < -5'sd8));
  reg [3:0] expected;
  always @* case (op)
    0: expected = add[3:0];
    1: expected = diff;
    2: expected = a & b;
    3: expected = a | b;
    4: expected = a ^ b;
    5: expected = ~a;
    6: expected = {a[2:0],1'b0};
    7: expected = {1'b0,a[3:1]};
  endcase
  assign ok_add = op != 0 || {carry,y} == add;
  assign ok_sub = op != 1 || (y == diff && carry == (a >= b));
  assign ok_logic = op < 2 || (y == expected && !carry);
  assign ok_flags = (zero == (expected == 0)) && (overflow == expected_overflow);
endmodule
