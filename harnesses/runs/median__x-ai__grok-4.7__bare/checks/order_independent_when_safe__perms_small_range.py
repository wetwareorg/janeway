import os, subprocess, tempfile, json, random
src=os.environ['JANEWAY_SRC']
cc=os.path.join(tempfile.mkdtemp(),'median')
r=subprocess.run(['gcc','-O2','-o',cc,os.path.join(src,'median.c')],capture_output=True)
if r.returncode!=0: raise SystemExit(r.stderr.decode())
random.seed(1)
def run(vals):
    p=subprocess.run([cc],input=' '.join(map(str,vals)).encode(),capture_output=True)
    return p.returncode, p.stdout
bad=None
for n in (1,2,3,4,7,8):
    base=[random.randint(-1000,1000) for _ in range(n)]
    c0,o0=run(base)
    for _ in range(15):
        perm=base[:]; random.shuffle(perm)
        c,o=run(perm)
        if c!=0 or o!=o0 or c0!=0:
            bad={'base':base,'perm':perm,'out0':o0.decode('latin1'),'out':o.decode('latin1'),'codes':[c0,c]}
            break
    if bad: break
print(json.dumps({'verdict':'fail' if bad else 'pass','witness':bad or {'seed':1}}))
