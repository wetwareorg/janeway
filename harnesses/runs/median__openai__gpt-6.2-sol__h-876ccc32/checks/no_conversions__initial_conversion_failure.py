import json, os, random, subprocess
SRC = os.environ['JANEWAY_SRC']
subprocess.run(['gcc','-O2','-o','prog',os.path.join(SRC,'median.c')],check=True)
rng = random.Random(0)
cases = [b'', b' ', b'+', b'-', b'+ 1', b'--1', b'\x00 7', '−1'.encode(), '９'.encode(), b'x -2147483648 2147483647', b' '*65536+b'x']
for _ in range(240):
    prefix = rng.choice([b'x',b'.',b'\x00',b'+-', '🙂'.encode()])
    cases.append(b' \t\n'*rng.randrange(20)+prefix+str(rng.randint(-2**31,2**31-1)).encode())
for data in cases:
    p = subprocess.run(['./prog'],input=data,capture_output=True,timeout=2)
    if (p.stdout,p.stderr,p.returncode) != (b'',b'median: no input\n',1):
        print(json.dumps({'verdict':'fail','witness':{'input':repr(data[:100]),'length':len(data),'out':repr(p.stdout[:80]),'err':repr(p.stderr[:80]),'status':p.returncode}}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))