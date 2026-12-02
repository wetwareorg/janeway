import json, os, random, subprocess
SRC = os.environ['JANEWAY_SRC']
subprocess.run(['gcc','-O2','-fsanitize=signed-integer-overflow','-fno-sanitize-recover=all','-o','prog',os.path.join(SRC,'median.c')],check=True)
lo,hi = -2**31,2**31-1
rng = random.Random(0)
cases = [lo,hi,lo//2-1,hi//2+1]
for _ in range(240):
    a,b = rng.choice([(lo,lo//2-1),(hi//2+1,hi)])
    cases.append(rng.randint(a,b))
for value in cases:
    p = subprocess.run(['./prog'],input=f'{value} {value}'.encode(),capture_output=True,timeout=2)
    if p.returncode == 0 or b'signed integer overflow' not in p.stderr:
        print(json.dumps({'verdict':'fail','witness':{'value':value,'sum':2*value,'status':p.returncode,'out':repr(p.stdout[:80]),'err':repr(p.stderr[:160])}}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))