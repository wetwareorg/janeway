import os, subprocess, tempfile, json
src=os.environ['JANEWAY_SRC']
cc=os.path.join(tempfile.mkdtemp(),'median')
r=subprocess.run(['gcc','-O2','-o',cc,os.path.join(src,'median.c')],capture_output=True)
if r.returncode!=0: raise SystemExit(r.stderr.decode())
cases=[b'', b'   \n\t\r\n', b'+', b'.', b'abc 12\n', b'\x00', b'0x10'[:0], b'++1\n', b'-', b'1e'[:0]]
cases=[b'', b'   \n\t\r\n', b'+\n', b'.\n', b'abc 12\n', b'\x00 5\n', b'++1\n', b'-\n']
bad=None
for c in cases:
    p=subprocess.run([cc],input=c,capture_output=True)
    if p.returncode!=1 or p.stdout!=b'' or p.stderr!=b'median: no input\n':
        bad={'input':c.decode('latin1'),'code':p.returncode,'stdout':p.stdout.decode('latin1'),'stderr':p.stderr.decode('latin1')}
        break
print(json.dumps({'verdict':'fail' if bad else 'pass','witness':bad or {'tried':[c.decode('latin1') for c in cases]}}))
