import os, subprocess, tempfile, json, random
src=os.environ['JANEWAY_SRC']
cc=os.path.join(tempfile.mkdtemp(),'median')
r=subprocess.run(['gcc','-O2','-o',cc,os.path.join(src,'median.c')],capture_output=True)
if r.returncode!=0: raise SystemExit(r.stderr.decode())
INT_MIN, INT_MAX = -2147483648, 2147483647
def trunc2(s):
    return s//2 if s>=0 else -((-s)//2)
def expect(vals):
    s=sorted(vals); n=len(s); a,b=s[n//2-1], s[n//2]; sm=a+b
    if sm>INT_MAX or sm<INT_MIN: return None
    return trunc2(sm)
def run(vals):
    inp=' '.join(str(v) for v in vals).encode()
    p=subprocess.run([cc],input=inp,capture_output=True)
    return p.returncode, p.stdout
random.seed(0)
pool=[INT_MIN, INT_MIN+1, -2, -1, 0, 1, 2, 5, INT_MAX-1, INT_MAX]
cases=[[INT_MAX, INT_MIN, 0, 1],[INT_MAX, INT_MIN, -2, -1, 0, 1],[INT_MIN, -100, -1, 0, 1, INT_MAX],[INT_MAX, INT_MAX, INT_MIN, INT_MIN, 3, 4, 5, 6]]
for n in (4,6,8,10):
    for _ in range(40):
        cases.append([random.choice(pool) for _ in range(n)])
bad=None; tried=0
for vals in cases:
    exp=expect(vals)
    if exp is None: continue
    tried+=1
    code, out = run(vals)
    ok=False
    if code==0:
        try: ok=int(out.strip())==exp and out.endswith(b'\n')
        except: ok=False
    if not ok:
        bad={'input':vals,'expected':exp,'code':code,'stdout':out.decode('latin1','replace')}
        break
print(json.dumps({'verdict':'fail' if bad else 'pass','witness':bad or {'tried':tried}}))
