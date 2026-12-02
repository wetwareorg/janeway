import json, os, random, subprocess, pathlib, itertools
SRC = os.environ['JANEWAY_SRC']
p = pathlib.Path(SRC) / 'intervals.js'
assert p.is_file()
rng = random.Random(0)
v = [-1.7976931348623157e308,-2**31,-5e-324,-0.0,0,5e-324,2**31-1,1.7976931348623157e308]
cases = [(a,b,c,d) for a,b,c,d in itertools.product(v,repeat=4) if a<=c<b]
for i in range(240):
    a,c = sorted(rng.choices(range(-100,101),k=2))
    cases.append((a,c+rng.randint(1,100),c,rng.randint(-200,200)))
js = '''const {merge}=require(process.argv[1]);const xs=JSON.parse(require('fs').readFileSync(0,'utf8'));
for(const [a,b,c,d] of xs){const r=merge([[a,b],[c,d]]), end=Math.max(b,d);
if(!Array.isArray(r)||r.length!==1||!Array.isArray(r[0])||r[0].length!==2||!Object.is(r[0][0],a)||!Object.is(r[0][1],end)){
console.log(JSON.stringify({verdict:'fail',witness:{input:[a,b,c,d],actual:r,expected:[[a,end]]}}));process.exit(0);}}
console.log(JSON.stringify({verdict:'pass',witness:xs.length}));'''
r = subprocess.run(['node','-e',js,str(p.resolve())],input=json.dumps(cases),text=True,capture_output=True,check=True,timeout=5)
print(json.dumps(json.loads(r.stdout)))