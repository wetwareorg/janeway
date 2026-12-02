import json, os, random, subprocess
SRC = os.environ['JANEWAY_SRC']
subprocess.run(['gcc','-O2','-o','prog',os.path.join(SRC,'median.c')],check=True)
rng = random.Random(0)
cases = [b'0',b'-2147483648',b'2147483647','1 🙂'.encode(),b'1 -',b'1\x002',b'0 '*65536]
for _ in range(240):
    vals = [rng.randint(-2**29,2**29) for _ in range(rng.choice([1,2,15,16,17,32,33,128]))]
    data = rng.choice([' ','\n','\v']).join(map(str,vals)).encode()
    cases.append(data+rng.choice([b'',b' \t',b' +',b' X 55',b'\x00 1','−9'.encode()]))
for data in cases:
    p = subprocess.run(['./prog'],input=data,capture_output=True,timeout=2)
    if (p.returncode,p.stderr) != (0,b''):
        print(json.dumps({'verdict':'fail','witness':{'input_prefix':repr(data[:100]),'length':len(data),'err':repr(p.stderr[:80]),'status':p.returncode}}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))