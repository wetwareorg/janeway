import json, os, random, subprocess, sys
SRC = os.environ['JANEWAY_SRC']
p = os.path.join(SRC,'wrap.py')
with open(p,'rb') as f:
    compile(f.read(),p,'exec')
rng = random.Random(0)
cases = [('', '0'), ('a','-0'), ('猫',' +٠ '), ('\u2003','-2_147_483_648'), ('x'*100000,str(-2**100))]
cases += [(''.join(rng.choices('abc猫🙂 \n\u2003',k=rng.randrange(80))),str(-rng.randrange(2**31))) for _ in range(200)]
for s,arg in cases:
    r = subprocess.run([sys.executable,'-X','utf8',p,arg,'99'],input=s.encode(),capture_output=True,timeout=3)
    last = r.stderr.splitlines()[-1:]
    if r.returncode != 1 or r.stdout != b'' or last != [b'ValueError: width must be positive']:
        print(json.dumps({'verdict':'fail','witness':[s[:80],len(s),arg,r.returncode,repr(r.stdout[:100]),repr(last)[:150]]}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))