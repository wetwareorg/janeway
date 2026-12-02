import json, os, random, subprocess
SRC = os.environ['JANEWAY_SRC']
subprocess.run(['gcc','-O2','-o','prog',os.path.join(SRC,'itoa.c')],check=True)
rng = random.Random(0)
cases = [[]] + [[s] for s in ['', '16', '37', '-2147483648', '2147483647', '雪', '9'*65536]]
cases += [[''.join(rng.choices('0123456789+- x雪\n',k=rng.randrange(80))) ] for _ in range(200)]
for args in cases:
    p = subprocess.run(['./prog',*args],capture_output=True)
    got = (p.returncode,p.stdout,p.stderr)
    if got != (2,b'',b'usage: itoa BASE N...\n'):
        print(json.dumps({'verdict':'fail','witness':{'args':[s[:80] for s in args],'got':repr(got)[:200]}}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))