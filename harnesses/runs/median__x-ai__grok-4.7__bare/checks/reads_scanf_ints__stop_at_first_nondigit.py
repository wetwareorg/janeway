import os, subprocess, tempfile, json
src=os.environ['JANEWAY_SRC']
cc=os.path.join(tempfile.mkdtemp(),'median')
r=subprocess.run(['gcc','-O2','-o',cc,os.path.join(src,'median.c')],capture_output=True)
if r.returncode!=0: raise SystemExit(r.stderr.decode())
def run(b):
    p=subprocess.run([cc],input=b,capture_output=True)
    return p.returncode, p.stdout
cases=[(b'1 2 bar 100 200\n', b'1\n'), (b'1,2,3\n', b'1\n'), (b'7abc 9\n', b'7\n'), (b'3 4 5xyz 99\n', b'4\n'), (b'0x10 8\n', b'0\n')]
bad=None
for inp, exp in cases:
    code, out = run(inp)
    if code!=0 or out!=exp:
        bad={'input':inp.decode(),'code':code,'stdout':out.decode('latin1'),'expected':exp.decode()}
        break
print(json.dumps({'verdict':'fail' if bad else 'pass','witness':bad or {'tried':[i.decode() for i,_ in cases]}}))
