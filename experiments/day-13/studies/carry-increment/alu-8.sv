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
