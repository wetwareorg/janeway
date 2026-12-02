import json, os, random, subprocess, pathlib, itertools
SRC = os.environ['JANEWAY_SRC']
p = pathlib.Path(SRC) / 'intervals.js'
assert p.is_file()
rng = random.Random(0)
v = [-1.7976931348623157e308,-2**31,-5e-324,-0.0,0,5e-324,2**31-1,1.7976931348623157e308]
cases = [(a,b,c,d) for a,b,c,d in itertools.product(v,repeat=4) if a>c]
for _ in range(240):
    c,a = sorted(rng.sample(range(-100,101),2))
    cases.append((a,rng.randint(-150,150),c,rng.randint(-150,150)))
js = '''const {merge}=require(process.argv[1]);const xs=JSON.parse(require('fs').readFileSync(0,'utf8'));
for(const [a,b,c,d] of xs){const expected=a<d?[[c,Math.max(b,d)]]:[[c,d],[a,b]];
for(const input of [[[a,b],[c,d]],[[c,d],[a,b]]]){const r=merge(input);
if(!Array.isArray(r)||r.length!==expected.length||expected.some((p,i)=>!Array.isArray(r[i])||r[i].length!==2||p.some((n,j)=>!Object.is(n,r[i][j])))){
console.log(JSON.stringify({verdict:'fail',witness:{input,actual:r,expected}}));process.exit(0);}}}
console.log(JSON.stringify({verdict:'pass',witness:xs.length*2}));'''
r = subprocess.run(['node','-e',js,str(p.resolve())],input=json.dumps(cases),text=True,capture_output=True,check=True,timeout=5)
print(json.dumps(json.loads(r.stdout)))