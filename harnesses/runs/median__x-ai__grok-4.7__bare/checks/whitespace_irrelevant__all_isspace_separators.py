import os, subprocess, tempfile, json
src=os.environ['JANEWAY_SRC']
cc=os.path.join(tempfile.mkdtemp(),'median')
r=subprocess.run(['gcc','-O2','-o',cc,os.path.join(src,'median.c')],capture_output=True)
if r.returncode!=0: raise SystemExit(r.stderr.decode())
base=b'1 2 3 4 10'
variants=[b'1\n2\n3\n4\n10\n', b'1\t2\t3\t4\t10', b'1\r\n2\r\n3\r\n4\r\n10', b'1\v2\f3\t4\n10\n', b'  1   2\n\n3\t\t4 10  ']
p0=subprocess.run([cc],input=base,capture_output=True)
bad=None
for v in variants:
    p=subprocess.run([cc],input=v,capture_output=True)
    if p.returncode!=p0.returncode or p.stdout!=p0.stdout:
        bad={'base':p0.stdout.decode(),'variant':v.decode('latin1'),'got':p.stdout.decode('latin1'),'code':p.returncode}
        break
print(json.dumps({'verdict':'fail' if bad else 'pass','witness':bad or {'stdout':p0.stdout.decode()}}))
