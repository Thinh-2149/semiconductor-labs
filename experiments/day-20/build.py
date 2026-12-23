import os,hashlib
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
from pathlib import Path
import json
data=Path('data.json').read_text()
labs=json.loads(data)
out=Path('deliverables')
out.mkdir(exist_ok=True)
html=Path('template.html').read_text(encoding='utf8').replace('DATAHERE',data)
(out/'Day-20-Signal-Atlas.html').write_bytes(html.encode())
for i,l in enumerate(labs):
    d=Path(l['name'].lower().replace(' ','-'))
    (d/'index.html').write_bytes(html.replace('window.onhashchange=show;show()',f"window.onhashchange=show;if(!location.hash)history.replaceState(null,'','#{i+1}');show()").encode())

for f,h in {'deliverables/Day-20-Signal-Atlas.html': '19f52bc513487769296a802b0b45a19d608af2c53fc6850b4bcfc2a390ad7dc4', 'bias-spring/index.html': 'aeef97b71667f95b6be3ec8522d2a5827504860d740d64a5cfba483b13fe5e47', 'cargo-lift/index.html': '509fb124b3e89db75740a0e73ee08cb7ef88ec6a450edc8fe924bc391dcac078', 'miller-bridge/index.html': '44951f415bf80847d1f5fc4a84834c864b541f99b2dd62dd49585ac8467cfc0f', 'bypass-tunnel/index.html': 'ecbdadd4c8c67cf9ab54b188c94f3fb9eeb985d61a4b9bcce70ba5bc7db57b38', 'gain-exchange/index.html': 'a9a3796d5d646a917a274da4f5b5f1df388bed348f7792b48e45a6e352fe8aeb', 'photon-desk/index.html': 'd284686610b52b88e53e3add9fa612a0ade7b520a2500d0ed0d90e423a551c81', 'resonant-ridge/index.html': '26897b193dd1bdc7227d9166cb82afadffa98c2d207972be471a5c53ee7e5bb6', 'signal-eclipse/index.html': 'beb4c6e29193aee28927b69ea67f98edd0d35fbc5f04408797364a5b7820708d', 'phase-loom/index.html': '07c9bcd875642a407604c23d3603f63f86db02c9e633f0087316cc42160315d4', 'peak-district/index.html': '5b2bb26a5a562241b98a6f412997e0d126d3800256fe1e63464fb47aba475d12'}.items():
    if hashlib.sha256(Path(f).read_bytes()).hexdigest()!=h: raise ValueError(f)
print('11 approved HTML digests verified')
