import os, subprocess, tempfile, json, resource
src=os.environ['JANEWAY_SRC']
path=os.path.join(src,'median.c')
text=open(path).read()
if 'malloc' not in text or 'qsort' not in text: raise SystemExit('not median src')
cc=os.path.join(tempfile.mkdtemp(),'median')
r=subprocess.run(['gcc','-O2','-o',cc,path],capture_output=True)
if r.returncode!=0: raise SystemExit(r.stderr.decode())
has_null = ('NULL' in text) or ('== 0' in text) or ('==0' in text)
def lim():
    resource.setrlimit(resource.RLIMIT_AS, (8*1024*1024, 8*1024*1024))
blob=b'1 '*200000
try:
    p=subprocess.run([cc],input=blob,capture_output=True,preexec_fn=lim)
    handled = p.returncode==1 and p.stderr==b'median: no input\n' and p.stdout==b''
    witness={'code':p.returncode,'stderr':p.stderr.decode('latin1','replace')[:80],'stdout':p.stdout.decode('latin1','replace')[:40],'null_check':has_null}
except Exception as e:
    handled=False
    witness={'exc':type(e).__name__,'null_check':has_null}
# claim says failure is NOT handled as no-input; that is broken only if it is handled that way or a NULL check exists
broken = handled or has_null
print(json.dumps({'verdict':'fail' if broken else 'pass','witness':witness}))
