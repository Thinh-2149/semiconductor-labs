"""Compare replay headline metrics across supported ngspice versions."""
from math import isclose
from pathlib import Path
import json
import sys

ref=json.loads(Path(__file__).with_name('reference-metrics.json').read_text(encoding='utf-8'))
data=json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
assert set(ref)=={lab['slug'] for lab in data}
for lab in data:
    for reference,variant in zip(ref[lab['slug']],lab['variants'],strict=True):
        actual=variant['metrics']
        assert actual.keys()==reference.keys()
        for metric,value in reference.items():
            assert isclose(actual[metric],value,rel_tol=.09,abs_tol=.025),(lab['slug'],metric,actual[metric],value)
print(f"Checked all {sum(len(x['variants']) for x in data)} variants against Day 11 reference metrics")
