from pathlib import Path
import json,sys,zipfile,hashlib
root=Path(__file__).resolve().parent
out=root/'deliverables';out.mkdir(exist_ok=True)
def read(f):return (root/f).read_text(encoding='utf8')
names=['Day-18-Power-Path','Day-19-Power-Control']
for n,prefix in enumerate(names):
    directory=root/f'day{18+n}'
    labs=json.loads(read(directory/'data.json'))
    assert len(labs)==10
    for j,l in enumerate(labs):l['partner']=labs[j^1]['slug']
    fields=dict(CSSFILE=read('base.css'),LOGIC=read('visual.js')+'\n'+read('controls.js'),HEADLINE=['POWER PATH','POWER CONTROL'][n],PAGECLASS=['analog','digital'][n],DATEVN=['21.12.2026','22.12.2026'][n],TECHNOLOGY=['NGSPICE · 18','SYSTEMVERILOG · 19'][n],COVER=['Điện đi đâu?','Nhịp điều khiển nguồn.'][n],INTRO=['Chọn một cặp mạch để xem dòng điện đi qua diode, tụ và transistor. Mỗi bài có ba phép đo.','Từ lúc bật nguồn đến khi gặp lỗi. Chọn một cặp bộ điều khiển và thử từng nhịp clock.'][n],FOOTNOTE=['Mô phỏng ngspice · Đồ thị dùng mẫu rút gọn. Số đo tính trên dữ liệu đầy đủ. Hình chuyển động minh họa nguyên lý.','Mô phỏng Icarus Verilog · Tổng hợp Yosys · Kịch bản đầu vào định sẵn. Mỗi bước hiển thị kết quả sau cạnh lên.'][n])
    html=read('index.tpl')
    for key,value in fields.items():html=html.replace(key,value)
    def write(path,data):
        path.write_bytes(html.replace('JSONDATA',json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')).encode())
    write(out/(prefix+'.html'),labs)
    for l in labs:write(directory/l['slug']/'demo.html',[l])

expected={'day18/bjt-fold-limit/demo.html': 'ce3ebdcdc30bac9494660a39de71f21a755e2ecaa116bc95a5ccbc46b40c23f3', 'day18/buck-inductor/demo.html': 'd861adb4193b79923c7146fb9e364a6e0eadab7671859878069fe3f9cdc8ac71', 'day18/diode-bridge/demo.html': '8120ca9d5d921dc9d65548a148aeac463a3235fe46b52c084d18a95a9cab3a0e', 'day18/flyback-decay/demo.html': 'cc4a0eaa568fa1db4b32bc9a6b08aa5a585494693b24a39ecd7f748962cabdd2', 'day18/greinacher/demo.html': '03486b3b2ece53263ad19a3f71a41918a7bde20ec5e1f918dacce7288942e9e6', 'day18/half-wave-store/demo.html': '0018c8f70b55db8a77073a77fcfea33e231056222f31453672fba959b7b9d86d', 'day18/pass-regulator/demo.html': '7c9665c0f636f6a10006249663e14bc0bfff4b31094988a65660bc0ea489ce66', 'day18/peak-memory/demo.html': '5543116b5f7d7bd91e4eb5510fb7da0c9e377daad564681bbf59e5c6c5d606ff', 'day18/pmos-inrush/demo.html': '3763768df5870b2234bc258e6854a09498f8456f1717f9a9a65c15539b2a1496', 'day18/zener-knee/demo.html': '8bb40a47c9f129017fcf5f3ff3c1e3a34caac8786cf7ffec1644c3aa9fc05d3c', 'day19/bor-release/demo.html': 'dd0c7a0bf04a0028db079be14d9c247498a94911b9acf4e24b21629782a85ad3', 'day19/density-mod/demo.html': '0d00998c062af4c107dcee1b16241f12f3ed37fc1934055f1dadd1aec1ff66c3', 'day19/energy-trip/demo.html': '448e9baab4c75ead73ce6a803b7a48a4090665735b17aff10987ea076ac438bb', 'day19/hiccup-retry/demo.html': '29bd4c86dcc546fdebee4c7a29bfeb6933e5a826e8c6dc4c6314001f28d21138', 'day19/nonoverlap/demo.html': 'a92c4df5b743ef06946e336cb84c65d61cd5a24f4b0be029248c109163d412b5', 'day19/phase-bank/demo.html': '6c3ab2e485fa6cf20995ecc9d4a0b8c8f22bc989a9df1ad2f99c1f82332f6691', 'day19/rail-order/demo.html': 'ceb92de9305a50c1b938c10a9a9603d9414a13c5759c00b4133ea78f58b5b990', 'day19/rail-slew/demo.html': '67634dcfc5486e7639eb60bc3314be8ed15356ff991653f72f08e74ac3cefe0f', 'day19/skip-reg/demo.html': '9a67ff413be92c221dd1e202ff45702da09cb6401a3c6b614d38c685ac076b27', 'day19/soft-ramp/demo.html': '611078302851ff80e60b5765cc317def3a50cc3c3e2f40323b28be3750da256d', 'deliverables/Day-18-Power-Path.html': '0c835422ff8434b792d04b45276eadd28647807bdb28802f94e90b382481cf76', 'deliverables/Day-19-Power-Control.html': '897c476a2442f1f4eb1b431c198daa029da1f73c24df915648dd8a90c7039c82'}
for f,sha in expected.items():
    if hashlib.sha256((root/f).read_bytes()).hexdigest()!=sha: raise ValueError(f)
print("Verified all 22 approved HTML files")
