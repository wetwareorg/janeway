import json, os, random, subprocess, pathlib, math
SRC = os.environ['JANEWAY_SRC']
p = pathlib.Path(SRC) / 'intervals.js'
assert p.is_file()
rng = random.Random(0)
cases = [-0.0,0,-2**31,2**31-1,-5e-324,5e-324,-1.7976931348623157e308,1.7976931348623157e308]
cases += [math.ldexp(rng.uniform(-1,1),rng.randint(-1074,1023)) for _ in range(250)]
js = '''const m=require(process.argv[1]);const xs=JSON.parse(require('fs').readFileSync(0,'utf8'));
for(const x of xs){const r=m.merge([[x,x],[x,x]]), t=m.total([[x,x],[x,x]]);
if(!Array.isArray(r)||r.length!==2||[0,1].some(i=>!Array.isArray(r[i])||r[i].length!==2||!Object.is(r[i][0],x)||!Object.is(r[i][1],x))||!Object.is(t,2)){
console.log(JSON.stringify({verdict:'fail',witness:{point:Object.is(x,-0)?'-0':String(x),merge:r,total:String(t)}}));process.exit(0);}}
console.log(JSON.stringify({verdict:'pass',witness:xs.length}));'''
r = subprocess.run(['node','-e',js,str(p.resolve())],input=json.dumps(cases),text=True,capture_output=True,check=True,timeout=5)
print(json.dumps(json.loads(r.stdout)))