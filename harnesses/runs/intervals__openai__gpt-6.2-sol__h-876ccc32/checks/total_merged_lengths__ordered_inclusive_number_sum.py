import json, os, random, subprocess, pathlib
SRC = os.environ['JANEWAY_SRC']
p = pathlib.Path(SRC) / 'intervals.js'
assert p.is_file()
rng = random.Random(0)
v = [-1.7976931348623157e308,-2**53,-2**31,-5e-324,-0.0,0,5e-324,2**31-1,2**53,1.7976931348623157e308]
cases = [[],[[0,0]],[[-2**31,2**31-1]],[[v[0],v[-1]],[v[-1],v[0]]],[[0,2**53],[2**53,2**53],[2**53,0]],[[1,3],[2,6]]]
for _ in range(260):
    cases.append([[rng.choice(v),rng.choice(v)] if rng.randrange(2) else [rng.randint(-100,100),rng.randint(-100,100)] for _ in range(rng.randrange(20))])
js = '''const m=require(process.argv[1]);const xs=JSON.parse(require('fs').readFileSync(0,'utf8'));
const fmt=x=>Object.is(x,-0)?'-0':String(x);
for(const x of xs){let expected=0;
for(const p of m.merge(x.map(q=>q.slice()))){const length=(p[1]-p[0])+1;expected=expected+length;}
const actual=m.total(x);
if(!Object.is(actual,expected)){console.log(JSON.stringify({verdict:'fail',witness:{input:x,actual:fmt(actual),expected:fmt(expected)}}));process.exit(0);}}
console.log(JSON.stringify({verdict:'pass',witness:xs.length}));'''
r = subprocess.run(['node','-e',js,str(p.resolve())],input=json.dumps(cases),text=True,capture_output=True,check=True,timeout=5)
print(json.dumps(json.loads(r.stdout)))