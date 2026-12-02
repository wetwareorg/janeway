import os, subprocess, tempfile, json
src=os.environ['JANEWAY_SRC']
cc=os.path.join(tempfile.mkdtemp(),'median')
r=subprocess.run(['gcc','-O2','-o',cc,os.path.join(src,'median.c')],capture_output=True)
if r.returncode!=0: raise SystemExit(r.stderr.decode())
# sorted -5,-4,-3,-1; middles -4,-3; sum -7; toward zero -3
p=subprocess.run([cc],input=b'-1 -5 -3 -4\n',capture_output=True)
got=p.stdout.decode('latin1')
fail=p.returncode!=0 or got!='-3\n'
print(json.dumps({'verdict':'fail' if fail else 'pass','witness':{'stdout':got,'code':p.returncode,'expected':'-3'}}))
