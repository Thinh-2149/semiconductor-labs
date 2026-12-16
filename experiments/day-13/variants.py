"""Generate the six structural add/sub paths behind one ALU interface."""

NAMES = ['carry_skip', 'carry_select', 'kogge_stone', 'sklansky', 'sparse_prefix', 'carry_increment']


def network(name, width):
    lines = []

    def bind(target, expr):
        lines.append(f'  wire {target} = {expr};')
        return target

    p = [f'p[{i}]' for i in range(width)]
    g = [f'g[{i}]' for i in range(width)]
    c = ['sub']
    if name in ('kogge_stone', 'sklansky', 'sparse_prefix'):
        if name == 'sparse_prefix':
            pp = [bind(f'pair_p{i}', f'{p[i+1]} & {p[i]}') for i in range(0, width, 2)]
            gg = [bind(f'pair_g{i}', f'{g[i+1]} | ({p[i+1]} & {g[i]})') for i in range(0, width, 2)]
        else:
            pp, gg = p[:], g[:]
        step = 1
        while step < len(pp):
            pn, gn = pp[:], gg[:]
            for i in range(len(pp)):
                lower = (i // step) * step - 1 if name == 'sklansky' else i - step
                if i >= step and (name != 'sklansky' or i % (2*step) >= step):
                    pn[i] = bind(f'p_{step}_{i}', f'{pp[i]} & {pp[lower]}')
                    gn[i] = bind(f'g_{step}_{i}', f'{gg[i]} | ({pp[i]} & {gg[lower]})')
            pp, gg = pn, gn
            step *= 2
        for i in range(width):
            term = f'{g[i]} | ({p[i]} & {c[i]})' if name == 'sparse_prefix' and i % 2 == 0 else (
                f'{gg[i//2 if name == "sparse_prefix" else i]} | '
                f'({pp[i//2 if name == "sparse_prefix" else i]} & sub)')
            c.append(bind(f'c{i+1}', term))
    elif name == 'carry_skip':
        for i in range(width):
            ripple = bind(f'r{i+1}', f'{g[i]} | ({p[i]} & {c[i]})')
            if i % 2:
                ripple = bind(f'c{i+1}', f'({p[i]} & {p[i-1]}) ? {c[i-1]} : {ripple}')
            c.append(ripple)
    else:
        for i in range(0, width, 2):
            # Compute the pair from a zero carry and select or increment locally.
            t = bind(f'zero_c{i+1}', g[i])
            u = bind(f'zero_c{i+2}', f'{g[i+1]} | ({p[i+1]} & {t})')
            if name == 'carry_select':
                one = bind(f'one_c{i+1}', f'{g[i]} | {p[i]}')
                two = bind(f'one_c{i+2}', f'{g[i+1]} | ({p[i+1]} & {one})')
                c.append(bind(f'c{i+1}', f'{c[i]} ? {one} : {t}'))
                c.append(bind(f'c{i+2}', f'{c[i]} ? {two} : {u}'))
            else:
                low = bind(f'base_s{i}', p[i])
                high = bind(f'base_s{i+1}', f'{p[i+1]} ^ {t}')
                c.append(bind(f'c{i+1}', f'{t} | ({low} & {c[i]})'))
                c.append(bind(f'c{i+2}', f'{u} | ({high} & {low} & {c[i]})'))
    bits = ', '.join(f'p[{i}] ^ {c[i]}' for i in reversed(range(width)))
    return '\n'.join(lines + [f'  wire [{width-1}:0] arithmetic = {{{bits}}};',
                              f'  wire arithmetic_carry = {c[-1]};'])


def common(top, width, arithmetic):
    return f'''module {top} (
  input wire [{width-1}:0] a, b,
  input wire [2:0] op,
  output reg [{width-1}:0] y,
  output wire carry, overflow, zero
);
  wire sub = op == 3'd1;
  wire [{width-1}:0] operand = b ^ {{{width}{{sub}}}};
  wire [{width-1}:0] p = a ^ operand;
  wire [{width-1}:0] g = a & operand;
{arithmetic}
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
  assign overflow = op < 2 && (a[{width-1}] != y[{width-1}]) &&
                    (a[{width-1}] == operand[{width-1}]);
  assign zero = y == 0;
endmodule
'''


def rtl(width):
    return '\n'.join(common(name, width, network(name, width)) for name in NAMES)
