import os, subprocess, tempfile, json
src=os.environ['JANEWAY_SRC']
cc=os.path.join(tempfile.mkdtemp(),'median')
r=subprocess.run(['gcc','-O2','-o',cc,os.path.join(src,'median.c')],capture_output=True)
if r.returncode!=0: raise SystemExit(r.stderr.decode())
p=subprocess.run([cc],input=b'-7\n',capture_output=True)
ok=p.returncode==0 and p.stdout==b'-7\n'
print(json.dumps({'verdict':'pass' if ok else 'fail','witness':{'stdout':p.stdout.decode('latin1'),'code':p.returncode}}))
