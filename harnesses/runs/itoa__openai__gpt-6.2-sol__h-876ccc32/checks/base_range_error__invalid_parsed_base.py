import json, os, random, re, subprocess
SRC = os.environ['JANEWAY_SRC']
subprocess.run(['gcc','-O2','-o','prog',os.path.join(SRC,'itoa.c')],check=True)
rng = random.Random(0)
bases = ['', '雪', '１', '1', '37', '0x10', '-2147483648', '2147483647', '\t+037雪', ' + 16']
bases += [rng.choice(['',' ','\t'])+str(rng.choice([rng.randint(-2**31,1),rng.randint(37,2**31-1)]))+rng.choice(['','x','雪']) for _ in range(200)]
for i,s in enumerate(bases):
    q = re.match(r'^[ \t\n\r\v\f]*([+-]?[0-9]+)',s)
    b = int(q[1]) if q else 0
    assert not 2 <= b <= 36
    args = [s,''] if i%2 else [s,'雪','2147483647']
    p = subprocess.run(['./prog',*args],capture_output=True,env={**os.environ,'LC_ALL':'C'})
    if (p.returncode,p.stdout,p.stderr) != (2,b'',b'itoa: base must be 2..36\n'):
        print(json.dumps({'verdict':'fail','witness':{'args':args,'base':b,'got':repr((p.returncode,p.stdout,p.stderr))[:200]}}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(bases)}))