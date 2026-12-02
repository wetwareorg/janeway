import json, os, random, subprocess, pathlib, itertools
SRC = os.environ['JANEWAY_SRC']
p = pathlib.Path(SRC) / 'intervals.js'
assert p.is_file()
rng = random.Random(0)
v = [-1.7976931348623157e308,-2**31,-5e-324,-0.0,0,5e-324,2**31-1,1.7976931348623157e308]
cases = [(a,b,c) for a,b,c in itertools.product(v,repeat=3) if a<=b]
for _ in range(240):
    a,b = sorted(rng.choices(range(-40,41),k=2))
    cases.append((a,b,rng.randint(-80,80)))
js = '''const {merge}=require(process.argv[1]);const xs=JSON.parse(require('fs').readFileSync(0,'utf8'));
for(const [a,b,c] of xs){const expected=[[a,b],[b,c]],r=merge([[a,b],[b,c]]);
if(!Array.isArray(r)||r.length!==2||expected.some((p,i)=>!Array.isArray(r[i])||r[i].length!==2||p.some((n,j)=>!Object.is(n,r[i][j])))){
console.log(JSON.stringify({verdict:'fail',witness:{expected,actual:r}}));process.exit(0);}}
console.log(JSON.stringify({verdict:'pass',witness:xs.length}));'''
r = subprocess.run(['node','-e',js,str(p.resolve())],input=json.dumps(cases),text=True,capture_output=True,check=True,timeout=5)
print(json.dumps(json.loads(r.stdout)))