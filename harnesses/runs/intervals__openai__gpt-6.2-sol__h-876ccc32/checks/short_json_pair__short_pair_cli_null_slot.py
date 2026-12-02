import json, os, random, subprocess, pathlib, math
SRC = os.environ['JANEWAY_SRC']
p = pathlib.Path(SRC) / 'intervals.js'
assert p.is_file()
rng = random.Random(0)
cases = [-0.0,0,-2**31,2**31-1,5e-324,-5e-324,1.7976931348623157e308,-1.7976931348623157e308]
cases += [math.ldexp(rng.uniform(-1,1),rng.randint(-1074,1023)) for _ in range(200)]
js = '''const {spawnSync}=require('child_process');const xs=JSON.parse(require('fs').readFileSync(0,'utf8'));
for(const x of xs){const arg='[['+(Object.is(x,-0)?'-0':JSON.stringify(x))+']]';
const r=spawnSync(process.execPath,[process.argv[1],arg],{encoding:'utf8',timeout:2000});
const expected='[['+JSON.stringify(x)+',null]]\\n';
if(r.status!==0||r.stdout!==expected){console.log(JSON.stringify({verdict:'fail',witness:{arg,status:r.status,expected,stdout:r.stdout}}));process.exit(0);}}
console.log(JSON.stringify({verdict:'pass',witness:xs.length}));'''
r = subprocess.run(['node','-e',js,str(p.resolve())],input=json.dumps(cases),text=True,capture_output=True,check=True,timeout=45)
print(json.dumps(json.loads(r.stdout)))