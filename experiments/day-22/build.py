from pathlib import Path
import json
p=Path(__file__).resolve().parent
data=(p/'data.json').read_text()
html=(p/'index.tpl').read_text(encoding='utf8').replace('DATAHERE',data)
dest=p/'deliverables'
dest.mkdir(exist_ok=True)
(dest/'Day-22-Logic-in-Motion.html').write_bytes(html.encode())
for i,l in enumerate(json.loads(data)):
    (p/'cells'/l['name'].lower()/'index.html').write_bytes(html.replace('window.onhashchange=show;show()',f"window.onhashchange=show;if(!location.hash)history.replaceState(null,'','#{i+1}');show()").encode())

import hashlib
for f,h in {'deliverables/Day-22-Logic-in-Motion.html': 'b6d13a58a5e1a9c8f12532eccf70c4e027fbc39d3035be9c0466ea57a87b3f95', 'cells/nand2/index.html': '61e32b2ecb7c130fc8fcda906541896ace0f02526c5edf5726748c18d7c270a8', 'cells/nor2/index.html': 'caffa76e2c2a29730055693d52ab69f0fa2dfa9cc6f59ee4503af161cb3b32c9', 'cells/aoi21/index.html': 'c765409f9e800cc6d95eafd9e812182342d79469e8b85029a1f61b8def51716b', 'cells/oai21/index.html': 'bcbfff2731fc645a193036072fc35e0a09b646bcfd7df99512af38e12c3634f7', 'cells/aoi22/index.html': '8861e251755555503dc3b200a83ab4ecaea16145a943eaa694fb9cc4ab0f88be', 'cells/oai22/index.html': 'e904550e4f0ed149dca6cf53bd705068cfddbc0f654d9cc5de3ccbb4999e2907', 'cells/xor2/index.html': 'c18f1807d48378f6d63f8e5b66454a4a8d89cb7c46f146c4eef9fafa4946cbe2', 'cells/xnor2/index.html': 'cb525b3c1ed630519e6b8fe619ab41adde1dcf912993c7311c62096f4b40e9d9', 'cells/maj3/index.html': '08e997bed8e7ac6233f89a3d84e2d5e1539b8756be7b08032474fd77f9dbb7a2', 'cells/par3/index.html': '5443b39a8408421f2da3d4f38358907a57b36b758d0c2c404ae19bb7acfd118d'}.items():
    if hashlib.sha256((p/f).read_bytes()).hexdigest()!=h: raise ValueError(f)
print('11 approved HTML digests verified')
