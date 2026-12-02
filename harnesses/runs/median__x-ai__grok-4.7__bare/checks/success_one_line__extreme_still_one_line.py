import os, subprocess, tempfile, json, re
src=os.environ['JANEWAY_SRC']
cc=os.path.join(tempfile.mkdtemp(),'median')
r=subprocess.run(['gcc','-O2','-o',cc,os.path.join(src,'median.c')],capture_output=True)
if r.returncode!=0: raise SystemExit(r.stderr.decode())
pat=re.compile(br'-?\d+\n\Z')
cases=[b'5\n', b'-3 9 1\n', b'2147483647 -2147483648 0 1\n', b'-2147483648 -2147483647 2147483647\n', b'1 2 3 4 5 6 7 8 9 10\n']
bad=None
for c in cases:
    p=subprocess.run([cc],input=c,capture_output=True)
    if p.returncode!=0 or not pat.fullmatch(p.stdout) or p.stderr!=b'':
        bad={'input':c.decode(),'code':p.returncode,'stdout':p.stdout.decode('latin1','replace'),'stderr':p.stderr.decode('latin1','replace')}
        break
print(json.dumps({'verdict':'fail' if bad else 'pass','witness':bad or {'n':len(cases)}}))
