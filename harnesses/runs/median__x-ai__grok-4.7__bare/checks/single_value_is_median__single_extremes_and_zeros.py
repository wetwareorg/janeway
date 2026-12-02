import os, subprocess, tempfile, json
src=os.environ['JANEWAY_SRC']
cc=os.path.join(tempfile.mkdtemp(),'median')
r=subprocess.run(['gcc','-O2','-o',cc,os.path.join(src,'median.c')],capture_output=True)
if r.returncode!=0: raise SystemExit(r.stderr.decode())
cases=[(b'0\n','0\n'),(b'-1','-1\n'),(b'2147483647','2147483647\n'),(b'-2147483648\n','-2147483648\n'),(b'0007','7\n'),(b'  -42  ','-42\n')]
bad=None
for inp, exp in cases:
    p=subprocess.run([cc],input=inp,capture_output=True)
    if p.returncode!=0 or p.stdout!=exp.encode():
        bad={'input':inp.decode(),'code':p.returncode,'stdout':p.stdout.decode('latin1'),'expected':exp}
        break
print(json.dumps({'verdict':'fail' if bad else 'pass','witness':bad or {'tried':[e for _,e in cases]}}))
