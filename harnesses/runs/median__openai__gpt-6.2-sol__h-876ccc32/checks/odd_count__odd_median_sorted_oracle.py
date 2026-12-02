import json, os, random, subprocess
SRC = os.environ['JANEWAY_SRC']
subprocess.run(['gcc','-O2','-o','prog',os.path.join(SRC,'median.c')],check=True)
rng = random.Random(0)
cases = [[0],[-2**31],[2**31-1],[0,-2**31,-1],[-1,2**31-2,0],list(range(16,-1,-1)),[4]*65537]
for _ in range(240):
    low = rng.choice([-2**31,-2**30,0,2**31-100])
    high = min(low+2**31-1,2**31-1)
    pool = [low,high]+[rng.randint(low,high) for _ in range(12)]
    cases.append(rng.choices(pool,k=rng.choice([1,3,7,15,17,31,33,65,129])))
for vals in cases:
    data = ' \t'.join(map(str,vals)).encode()+'🙂 99'.encode()
    p = subprocess.run(['./prog'],input=data,capture_output=True,timeout=2)
    expected = sorted(vals)[len(vals)//2]
    if p.stdout != f'{expected}\n'.encode():
        print(json.dumps({'verdict':'fail','witness':{'n':len(vals),'prefix':vals[:12],'expected':expected,'out':repr(p.stdout[:80])}}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))