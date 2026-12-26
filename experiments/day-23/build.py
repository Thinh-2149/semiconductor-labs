from pathlib import Path
import json
p=Path(__file__).resolve().parent
data=(p/'data.json').read_text()
html=(p/'studio.html').read_text(encoding='utf8').replace('LOADLABS',data)
dest=p/'deliverables'
dest.mkdir(exist_ok=True)
(dest/'Day-23-Wafer-Sort.html').write_bytes(html.encode())
for i,l in enumerate(json.loads(data)):
    (p/'labs'/l['slug']/'index.html').write_bytes(html.replace('window.onhashchange=show;show()',f"window.onhashchange=show;if(!location.hash)history.replaceState(null,'','#{i+1}');show()").encode())

import hashlib
for f,h in {'deliverables/Day-23-Wafer-Sort.html': 'a01d6d68c3812521a902bc4d3813e998550045dcd9ff8da19eb7778ee7ae3d68', 'labs/edge_mask/index.html': '6aa11a58c06cb970fd7fc8db676be8e9aefffc3e6ef3e1000a33085a88c670ec', 'labs/reticle_map/index.html': '9f7ed6387fee5a25b024dc513c16e9272b07c403e5307f4eb24f2d4f573c64fc', 'labs/probe_path/index.html': 'e97d7eec8d5cb146aac109d634a757b54fe1126fb3d06904b09c2029ceaace78', 'labs/site_enable/index.html': '7d9d184a1e9a043b0c275d43f0a7ec05f687f86df6a080919ec963737c9b26e1', 'labs/speed_bin/index.html': '47ae99cf007c0568696218d44969a4771a37bfee46c08be83e87e030865c49a4', 'labs/guard_band/index.html': '44506835bcc0a7b74d86f958b7c8b4b93281aada6efba89da24f721c55cbda71', 'labs/cluster_vote/index.html': '561c2867042487016965402a8914c94a44129296eca0e50cf504a4632e3fd407', 'labs/row_burst/index.html': 'a372da14d3df2b5413d69702513f01117a66a31e21d78f478681b58bed854032', 'labs/yield_monitor/index.html': '921a77c348479c39e149f0f29096fdb99a0e70010c55a191db75339f72a93e3b', 'labs/trip_latch/index.html': 'b48be04b3b65551e122ee1837e29b67cff554f44193b9583eaffcc4aa701c8aa'}.items():
    if hashlib.sha256((p/f).read_bytes()).hexdigest()!=h: raise ValueError(f)
print('11 approved HTML digests verified')
