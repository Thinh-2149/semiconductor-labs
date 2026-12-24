from pathlib import Path
import json
p=Path(__file__).resolve().parent
data=(p/'data.json').read_text()
html=(p/'studio.html').read_text(encoding='utf8').replace('LOADLABS',data)
dest=p/'deliverables'
dest.mkdir(exist_ok=True)
(dest/'Day-21-Pixel-Works.html').write_bytes(html.encode())
for i,l in enumerate(json.loads(data)):
    (p/'labs'/l['slug']/'index.html').write_bytes(html.replace('window.onhashchange=route;route()',f"window.onhashchange=route;if(!location.hash)history.replaceState(null,'','#{i+1}');route()").encode())

import hashlib
for f,h in {'deliverables/Day-21-Pixel-Works.html': 'fd2f9fec5177fc8dac690eff851013e2122632029aa0e0676fe50cbc38f1d76d', 'labs/black-level/index.html': 'c2ef0f8368eacf856fd687c6b83e03405a63d228a7e6ed924ac16547470b9adf', 'labs/shading-correction/index.html': 'bedfbe52952787cf3602d8b22e7cc1eb891785261ef8570823ef4b10c705cca6', 'labs/hot-pixel-repair/index.html': '814cdd992f3af93fe955153996c866d91597a2c92972ba47a6617739ef4c2b8f', 'labs/median-filter/index.html': '412d3ffd9d5019ce3242e8d31899debf0cac2b4914713b1df9b1265b5cf0f857', 'labs/rgb-to-luma/index.html': '201a80d5697a4d0246be5ff8118d3415288b023d252309dee7141e52b7524ab6', 'labs/color-spread/index.html': 'b74f98a4ef44e29e9898f2a87c004691d45b986b366ad9b60cee21f5e66a5361', 'labs/gaussian-blur/index.html': '566610ed0205fc21a40947d5e1d112a9033f7dc4bde7aad8a2de15e580e6096d', 'labs/laplacian-sharpen/index.html': '3900c17ba02312535204d90b1c247b4d24d8ab3ad72d012b5d9d63dd630f83b9', 'labs/sobel-edges/index.html': '33af48c74de853ae68ce635a50acb8ba25dfcf61649020b68e3ae14924ee4fec', 'labs/adaptive-threshold/index.html': '042b47934829a962154ee235546d035f2e4dcad363050e3f193a82ffdef5c48e'}.items():
    if hashlib.sha256((p/f).read_bytes()).hexdigest()!=h: raise ValueError(f)
print('11 approved HTML digests verified')
