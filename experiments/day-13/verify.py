"""Generate RTL and reproduce the simulations, SAT proofs and gate counts."""

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import argparse
import csv
import json
import os
import random
import subprocess

from variants import NAMES, rtl

ROOT = Path(__file__).resolve().parent
GROUPS = ['add_value_and_carry', 'subtract_value_and_no_borrow', 'logic_and_one_bit_shifts', 'status_flags']


def write(path, value):
    path.write_text(value, encoding='utf-8', newline='\n')


def oracle(a, b, op, width):
    mask = (1 << width) - 1
    limit = 1 << (width - 1)
    value = (a+b, a-b, a&b, a|b, a^b, ~a, a<<1, a>>1)[op] & mask
    sa, sb = (x if x < limit else x-2*limit for x in (a, b))
    exact = sa + sb if op == 0 else sa - sb
    carry = (a+b > mask) if op == 0 else (a >= b) if op == 1 else False
    overflow = op < 2 and not -limit <= exact < limit
    return value, int(carry), int(overflow), int(value == 0)


def proof_modules(width):
    out = []
    maxval = (1 << (width - 1)) - 1
    for idx, dut in enumerate(NAMES):
        out.append(f'''module proof_{idx} (input [{width-1}:0] a,b, input [2:0] op,
    output ok_add, ok_sub, ok_logic, ok_flags);
  wire [{width-1}:0] y;
  wire carry, overflow, zero;
  {dut} dut (a,b,op,y,carry,overflow,zero);
  wire [{width}:0] add = {{1'b0,a}} + {{1'b0,b}};
  wire [{width-1}:0] diff = a - b;
  wire signed [{width}:0] left = {{a[{width-1}],a}};
  wire signed [{width}:0] right = {{b[{width-1}],b}};
  wire signed [{width}:0] exact = op == 0 ? left + right : left - right;
  wire expected_overflow = op < 2 && ((exact > {width+1}'sd{maxval}) ||
      (exact < -{width+1}'sd{maxval+1}));
  reg [{width-1}:0] expected;
  always @* case (op)
    0: expected = add[{width-1}:0];
    1: expected = diff;
    2: expected = a & b;
    3: expected = a | b;
    4: expected = a ^ b;
    5: expected = ~a;
    6: expected = {{a[{width-2}:0],1'b0}};
    7: expected = {{1'b0,a[{width-1}:1]}};
  endcase
  assign ok_add = op != 0 || {{carry,y}} == add;
  assign ok_sub = op != 1 || (y == diff && carry == (a >= b));
  assign ok_logic = op < 2 || (y == expected && !carry);
  assign ok_flags = (zero == (expected == 0)) && (overflow == expected_overflow);
endmodule
''')
    return '\n'.join(out)


def execute(cmd, directory, env, name, windows_output=None):
    result = subprocess.run(cmd, cwd=directory, env=env, check=False, capture_output=True, text=True,
                            encoding='utf-8', errors='replace', timeout=100)
    write(directory/name, result.stdout + result.stderr)
    # The Windows Icarus driver can fault during teardown after emitting bytecode.
    cleanup_fault = (windows_output and os.name == 'nt' and result.returncode == 3221225477
                     and not result.stderr.strip() and windows_output.is_file() and windows_output.stat().st_size)
    if result.returncode and not cleanup_fault:
        raise RuntimeError(f'{name}: {result.returncode}\n{(result.stdout+result.stderr)[-2200:]}')
    return result.stdout


def examples(width):
    size = 1 << width
    if width == 4:
        return [(a,b,op) for op in range(8) for a in range(size) for b in range(size)]
    rng = random.Random(1316)
    boundary = (0,1,2,size//2-1,size//2,size//2+1,size-2,size-1)
    return [(a,b,op) for op in range(8) for a in boundary for b in boundary] + [
        (rng.randrange(size),rng.randrange(size),rng.randrange(8)) for _ in range(1024)]


def simulate(width, directory, args, env):
    vectors = examples(width)
    # Packed file avoids any simulator-specific SystemVerilog I/O.
    packed_width = width*3+6
    packed = []
    for a,b,op in vectors:
        y,c,v,z = oracle(a,b,op,width)
        value = (((((a << width) | b) << 3 | op) << width | y) << 3) | (c << 2) | (v << 1) | z
        packed.append(f'{value:0{(packed_width+3)//4}x}')
    write(directory/'fixture.hex','\n'.join(packed)+'\n')
    outputs = '\n'.join(f'  wire [{width+2}:0] observed{i};\n'
                         f'  {name} d{i}(a,b,op,observed{i}[{width+2}:3],observed{i}[2],observed{i}[1],observed{i}[0]);'
                         for i,name in enumerate(NAMES))
    checks = '\n'.join(f'      if (observed{i} !== {{y,flags}}) $fatal(1,"DUT {name}, vector %0d",k);'
                       for i,name in enumerate(NAMES))
    write(directory/'test.sv',f'''module test;
  reg [{width-1}:0] a,b,y;
  reg [2:0] op,flags;
  reg [{packed_width-1}:0] vectors [0:{len(vectors)-1}];
{outputs}
  integer k;
  initial begin
    $readmemh("fixture.hex", vectors);
    for (k=0;k<{len(vectors)};k=k+1) begin
      {{a,b,op,y,flags}} = vectors[k];
      #1;
{checks}
      $display("%0d,%0d,%0d,%0d,%0d,%0d,%0d",a,b,op,observed0[{width+2}:3],observed0[2],observed0[1],observed0[0]);
    end
    $display("PASS %0d vectors across six DUTs", k);
    $finish;
  end
endmodule
''')
    bytecode = directory/'design.vvp'
    bytecode.unlink(missing_ok=True)
    execute([args.iverilog,'-g2012','-s','test','-o','design.vvp','rtl.sv','test.sv'],directory,env,
            'compile.log',windows_output=bytecode)
    log = execute([args.vvp,'design.vvp'],directory,env,'simulation.log')
    data = [list(map(int,r)) for r in csv.reader(line for line in log.splitlines() if ',' in line)]
    assert len(data)==len(vectors) and f'PASS {len(vectors)}' in log
    assert all(tuple(row[3:])==oracle(*row[:3],width) for row in data)
    write(directory/'vectors.csv','a,b,op,y,carry,overflow,zero\n'+'\n'.join(','.join(map(str,r)) for r in data)+'\n')
    print(width, 'bit simulation PASS', len(data), flush=True)
    return data


def formal(width, idx, name, directory, args, env):
    proof = directory/name
    proof.mkdir(exist_ok=True)
    write(proof/'design.sv',(directory/'rtl.sv').read_text(encoding='utf-8')+proof_modules(width))
    sat = '\n'.join(f'sat -verify -set-def-inputs -prove {prop} 1' for prop in ('ok_add','ok_sub','ok_logic','ok_flags'))
    write(proof/'formal.ys',f'read_verilog -sv design.sv\nprep -top proof_{idx} -flatten\n{sat}\n')
    write(proof/'synth.ys',f'read_verilog -sv design.sv\nsynth -top {name} -noabc\ncheck -assert\nstat\nwrite_json mapped.json\n')
    def run(script, log, *rest):
        if args.yosys:
            return execute([args.yosys,'-Q','-T','-s',script],proof,env,log)
        return execute([args.node,str(ROOT/'yosys-check.mjs'),'design.sv',script,log,*rest],proof,env,log)
    log = run('formal.ys','formal.log')
    assert log.count('SAT proof finished - no model found: SUCCESS!')==4, name
    run('synth.ys','synthesis.log','mapped.json')
    net = json.loads((proof/'mapped.json').read_text(encoding='utf-8'))['modules'][name]
    counts = {}
    for cell in net['cells'].values():
        kind = cell['type']
        counts[kind] = counts.get(kind,0)+1
    print(width, name, 'four SAT proofs PASS', sum(counts.values()), 'generic gates', flush=True)
    return {'name':name,'groups':GROUPS,'gates':counts}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=ROOT/'evidence')
    for command in ('iverilog','vvp','node'):
        parser.add_argument(f'--{command}',default=command)
    parser.add_argument('--yosys',help='Path to native Yosys. Defaults to the workspace WASM tool.')
    args = parser.parse_args()
    root = args.output.resolve()
    root.mkdir(parents=True,exist_ok=True)
    evidence = {}
    for width in (4,8):
        directory = root/str(width)
        directory.mkdir(exist_ok=True)
        write(directory/'rtl.sv',rtl(width))
        rows = simulate(width,directory,args,os.environ)
        with ThreadPoolExecutor(max_workers=3) as pool:
            jobs=[pool.submit(formal,width,i,name,directory,args,os.environ) for i,name in enumerate(NAMES)]
            checks=[job.result() for job in jobs]
        evidence[width] = {'width':width,'vectors':len(rows),'rows':rows,'variants':checks}
    write(root/'results.json',json.dumps(evidence,separators=(',',':'))+'\n')


if __name__=='__main__':
    main()
