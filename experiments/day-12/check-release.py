from math import isclose
from pathlib import Path
import json
import sys

expected=json.loads(Path(__file__).with_name('reference-metrics.json').read_text(encoding='utf-8'))
actual=json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
assert {x['slug'] for x in actual}==expected.keys()
for item in actual:
    for i,case in enumerate(item['variants']):
        n=expected[item['slug']][i]
        assert n.keys()==case['metrics'].keys()
        for k,v in n.items():
            assert isclose(v,case['metrics'][k],rel_tol=.08,abs_tol=.03),(item['slug'],k,v,case['metrics'][k])
print('Day 12: checked all 30 ngspice cases and mixed-signal reference metrics')
