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
