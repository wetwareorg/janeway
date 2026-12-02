import json, os, random, subprocess, pathlib
SRC = os.environ['JANEWAY_SRC']
p = pathlib.Path(SRC) / 'intervals.js'
assert p.is_file()
rng = random.Random(0)
cases = [[], [[-0.0,0]], [[2,9],[0,3]], [[2**31-1,0],[-2**31,2**31-1]]]
cases += [[[rng.randint(-20,20),rng.randint(-20,20)] for _ in range(rng.randrange(20))] for _ in range(240)]
js = '''const {merge}=require(process.argv[1]);
const xs=JSON.parse(require('fs').readFileSync(0,'utf8'));const shared=[1,3];xs.push([shared,[0,2],shared]);
for(const x of xs){const refs=x.slice(), original=x.map(p=>p.slice());let error;
try{merge(x);}catch(e){error=String(e);}
if(error||x.length!==refs.length||refs.some((p,i)=>p!==x[i]||p.length!==2||!Object.is(p[0],original[i][0])||!Object.is(p[1],original[i][1]))){
console.log(JSON.stringify({verdict:'fail',witness:{before:original,after:x,error}}));process.exit(0);}}
console.log(JSON.stringify({verdict:'pass',witness:xs.length}));'''
r = subprocess.run(['node','-e',js,str(p.resolve())],input=json.dumps(cases),text=True,capture_output=True,check=True,timeout=5)
print(json.dumps(json.loads(r.stdout)))