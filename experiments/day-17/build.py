from pathlib import Path
import json,zipfile,hashlib,sys
p=Path(__file__).parent
out=p/'deliverables'
out.mkdir(exist_ok=True)
def read(name):return (p/name).read_text(encoding='utf8')
labs=json.loads(read('results.json'))
template=read('template.html').replace('CSS17',read('style.css')+read('desk.css')).replace('JS17',read('draw.js')+'\n'+read('ui.js')+'\n'+read('desk.js'))
def write(data,path):
    path.write_bytes(template.replace('DATA17',json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')).encode())
review=out/'Day-17-Signal-Studio.html'
write(labs,review)
for l in labs:write([l],p/'labs'/l['slug']/'demo.html')

expected={'deliverables/Day-17-Signal-Studio.html': '68dfe3bfc5f005f5779ff4b32abd52bc58cdcc0be1347434228931e2bb43c0a5', 'labs/dark-clamp/demo.html': 'a135ed6fab6677ca1fa780d6f1c8ac7194557746b3d3c61fd3e7170ad6adb4e7', 'labs/solar-argmax/demo.html': '9dd9fcfd743eba41970be248cdcb34f50ad1f4926b2bf90b1bcd35e0d4917b6b', 'labs/thermal-trip/demo.html': '655e1e7cf6a138c77460550d3731d74d7201fd04f2e1a3ce10754356493f01fb', 'labs/ptat-scale/demo.html': '6c996ca2b790e1f6438a1ecdb0f5df71cd7d714aff3224115690ca60f7e632ac', 'labs/strain-tare/demo.html': '2f0ff5fc899cf218caa5d2e43ac42de47f6fd17c60ec608927ef345df4d8594a', 'labs/hall-reversals/demo.html': '389f66d9a1fd05154ff72f9a7644784f402faa8bf70f126fc60bbf82759a8795', 'labs/impact-envelope/demo.html': 'eaa6601845c24b733d6478a9eb07fafb3aa25c05d116c90ed304a0ff7eb694c9', 'labs/touch-latency/demo.html': '2b7c94c523087996fda4efd00c11016aeb61dedd07cca15e590f6da41f2b3487', 'labs/ntc-median/demo.html': '8a46428023a3aa7298be0a466d7ba85d2da88f0beb7e94f2425c2952475bc6bf', 'labs/lead-trim/demo.html': '5d0aca4a9184cb57ae1889114ddfd0eb28ec4fed331be91b044d0f45c20c4618'}
for file,sha in expected.items():
    if hashlib.sha256((p/file).read_bytes()).hexdigest()!=sha: raise ValueError(file)
print("All 11 HTML files match the approved Sensor RTL release.")
