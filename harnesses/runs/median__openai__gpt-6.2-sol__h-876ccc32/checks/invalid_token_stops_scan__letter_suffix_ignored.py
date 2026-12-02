import json, os, random, string, subprocess
SRC = os.environ['JANEWAY_SRC']
subprocess.run(['gcc','-O2','-o','prog',os.path.join(SRC,'median.c')],check=True)
rng = random.Random(0)
cases = [([0],c+' -90 -91 -92') for c in string.ascii_letters]
cases += [([-2**31],'x 0'),([2**31-1],'Z🙂 0'),([0]*65537,'a 1 2')]
for _ in range(240):
    vals = [rng.randint(-100,100) for _ in range(rng.choice([1,2,15,16,17,33]))]
    tail = rng.choice(string.ascii_letters)+rng.choice(['','12','🙂','\x00'])+' '+('9999 '*40)
    cases.append((vals,tail))
for vals,tail in cases:
    ordered = sorted(vals)
    mid = len(vals)//2
    total = ordered[mid-1]+ordered[mid] if len(vals)%2 == 0 else 0
    expected = ordered[mid] if len(vals)%2 else (abs(total)//2)*(-1 if total < 0 else 1)
    data = ' '.join(map(str,vals))+rng.choice([' ','\t','\r\n','\v'])+tail
    p = subprocess.run(['./prog'],input=data.encode(),capture_output=True,timeout=2)
    if (p.stdout,p.stderr,p.returncode) != (f'{expected}\n'.encode(),b'',0):
        print(json.dumps({'verdict':'fail','witness':{'n':len(vals),'prefix':vals[:10],'tail':tail[:50],'expected':expected,'out':repr(p.stdout[:80]),'err':repr(p.stderr[:80]),'status':p.returncode}}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))