from hashlib import sha256
from pathlib import Path
import json
import sys

lab=Path(__file__).resolve().parent
run=Path(sys.argv[1])
expected=json.loads((lab/'reference.json').read_text(encoding='utf-8'))
actual=json.loads((run/'results.json').read_text(encoding='utf-8'))
data=json.loads((lab/'demo-data.js').read_text(encoding='utf-8').removeprefix('window.day13Data = ').rstrip(';\n'))
assert expected.keys()==actual.keys()
assert data['rows']==actual['4']['rows']
for width, record in expected.items():
    assert record['vectors']==actual[width]['vectors']
    assert record['vector_sha256']==sha256((run/width/'vectors.csv').read_bytes()).hexdigest()
    assert [item['groups'] for item in record['variants']]==[item['groups'] for item in actual[width]['variants']]
    assert [item['name'] for item in record['variants']]==[item['name'] for item in actual[width]['variants']]
    assert record['variants']==data['metrics'][width]
print('Day 13: simulation and SAT checks passed; replay vectors match the approval build')
