import json, os, random, subprocess
SRC = os.environ['JANEWAY_SRC']
subprocess.run(['gcc','-O2','-o','prog',os.path.join(SRC,'itoa.c')],check=True)
def enc(n,b):
    q,r = divmod(abs(n),b)
    return ('-' if n<0 else '')+(enc(q,b) if q else '')+'0123456789abcdefghijklmnopqrstuvwxyz'[r]
rng = random.Random(0)
cases = [(str(b),['','雪','2147483647','-2147483647'],[0,0,2147483647,-2147483647]) for b in range(2,37)]
for _ in range(200):
    s = str(rng.randint(2,36)).zfill(rng.randint(2,20))
    nums = [rng.randint(-2147483647,2147483647) for _ in range(rng.randint(1,8))]
    cases.append((s,list(map(str,nums)),nums))
for s,args,nums in cases:
    want = ''.join(enc(n,int(s))+'\n' for n in nums).encode()
    for spelling in (s,s+'x'):
        p = subprocess.run(['./prog',spelling,*args],capture_output=True,env={**os.environ,'LC_ALL':'C'})
        if (p.returncode,p.stdout,p.stderr) != (0,want,b''):
            print(json.dumps({'verdict':'fail','witness':{'base':spelling,'args':args,'want':repr(want)[:150],'got':repr((p.returncode,p.stdout,p.stderr))[:150]}}))
            raise SystemExit
print(json.dumps({'verdict':'pass','witness':2*len(cases)}))