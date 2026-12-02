import json, os, random, subprocess
SRC = os.environ['JANEWAY_SRC']
subprocess.run(['gcc','-O2','-o','prog',os.path.join(SRC,'median.c')],check=True)
rng = random.Random(0)
cases = [[-2,-1],[-1,0],[-2**31,-1,0,0],[-1,0,1,2**31-1],[0,2**31-1],[-2**30,-2**30],[0]*65536]
while len(cases) < 247:
    low = rng.choice([-2**31,-2**30,-100,0])
    high = low+2**31-1
    vals = rng.choices([low,high]+[rng.randint(low,high) for _ in range(16)],k=rng.choice([2,4,16,18,32,34,66,130]))
    ordered = sorted(vals)
    mid = len(vals)//2
    if -2**31 <= ordered[mid-1]+ordered[mid] < 2**31:
        cases.append(vals)
for vals in cases:
    ordered = sorted(vals)
    mid = len(vals)//2
    total = ordered[mid-1]+ordered[mid]
    expected = (abs(total)//2)*(-1 if total < 0 else 1)
    data = '\n'.join(map(str,vals)).encode()+'🙂 17'.encode()
    p = subprocess.run(['./prog'],input=data,capture_output=True,timeout=2)
    if p.stdout != f'{expected}\n'.encode():
        print(json.dumps({'verdict':'fail','witness':{'n':len(vals),'prefix':vals[:12],'expected':expected,'out':repr(p.stdout[:80])}}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))