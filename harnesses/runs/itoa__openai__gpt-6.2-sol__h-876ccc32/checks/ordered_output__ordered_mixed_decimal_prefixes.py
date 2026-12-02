import json, os, random, re, subprocess
SRC = os.environ['JANEWAY_SRC']
subprocess.run(['gcc','-O2','-o','prog',os.path.join(SRC,'itoa.c')],check=True)
def parse(s):
    q = re.match(r'^[ \t\n\r\v\f]*([+-]?[0-9]+)',s)
    return int(q[1]) if q else 0
def digits(n,b):
    if n < 0: return '-'+digits(-n,b)
    q,r = divmod(n,b)
    return (digits(q,b) if q else '')+'0123456789abcdefghijklmnopqrstuvwxyz'[r]
rng = random.Random(0)
pool = ['', '雪', '１２', '\t+00012雪', '-2147483647', '2147483647', '0', '-1', '1']
cases = [('2',['']), ('36',pool), ('\t+016雪',pool*300)]
for _ in range(200):
    b = str(rng.randint(2,36))+rng.choice(['','x','雪'])
    args = [rng.choice(pool+[str(rng.randint(-2147483647,2147483647))+'x']) for _ in range(rng.randint(1,15))]
    cases.append((b,args))
for b,args in cases:
    want = ''.join(digits(parse(s),parse(b))+'\n' for s in args).encode()
    p = subprocess.run(['./prog',b,*args],capture_output=True,env={**os.environ,'LC_ALL':'C'})
    if (p.returncode,p.stdout,p.stderr) != (0,want,b''):
        print(json.dumps({'verdict':'fail','witness':{'base':b,'count':len(args),'args':args[:12],'expected':repr(want[:100]),'actual':repr((p.returncode,p.stdout[:100],p.stderr[:100]))}}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))