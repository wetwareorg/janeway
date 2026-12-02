import json, os, random, subprocess, pathlib
SRC = os.environ['JANEWAY_SRC']
p = pathlib.Path(SRC) / 'intervals.js'
assert p.is_file()
rng = random.Random(0)
v = [-0.0, 0, -2**31, 2**31-1, -5e-324, 5e-324, -1.7976931348623157e308, 1.7976931348623157e308]
cases = [[a,b] for a in v for b in v]
cases += [[rng.uniform(-100,100),rng.uniform(-100,100)] for _ in range(240)]
js = '''const {merge}=require(process.argv[1]);
const xs=JSON.parse(require('fs').readFileSync(0,'utf8'));
for(const [a,b] of xs){const r=merge([[a,b]]);
if(!Array.isArray(r)||r.length!==1||!Array.isArray(r[0])||r[0].length!==2||!Object.is(r[0][0],a)||!Object.is(r[0][1],b)){
const fmt=x=>Object.is(x,-0)?'-0':String(x);
console.log(JSON.stringify({verdict:'fail',witness:{a:fmt(a),b:fmt(b),result:r}}));process.exit(0);}}
console.log(JSON.stringify({verdict:'pass',witness:xs.length}));'''
r = subprocess.run(['node','-e',js,str(p.resolve())],input=json.dumps(cases),text=True,capture_output=True,check=True,timeout=5)
print(json.dumps(json.loads(r.stdout)))