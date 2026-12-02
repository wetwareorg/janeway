import json, os, random, subprocess
SRC = os.environ['JANEWAY_SRC']
subprocess.run(['gcc','-O2','-o','prog',os.path.join(SRC,'median.c')],check=True)
rng = random.Random(0)
ws = [' ', '\t', '\n', '\r', '\v', '\f', '\u00a0', '\u2003', '\u2028', '\u3000']
cases = ['', *ws, ' \t\v\f\r\n'*20000]
for _ in range(240):
    cases.append(''.join(rng.choices(ws,k=rng.randrange(129))))
for text in cases:
    p = subprocess.run(['./prog'],input=text.encode(),capture_output=True,timeout=2)
    if (p.stderr,p.returncode) != (b'median: no input\n',1):
        print(json.dumps({'verdict':'fail','witness':{'input_prefix':text[:80],'length':len(text),'err':repr(p.stderr[:80]),'status':p.returncode}}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))