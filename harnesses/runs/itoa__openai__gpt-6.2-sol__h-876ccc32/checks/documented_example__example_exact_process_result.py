import json, os, subprocess
SRC = os.environ['JANEWAY_SRC']
subprocess.run(['gcc','-O2','-o','prog',os.path.join(SRC,'itoa.c')],check=True)
args = ['16','255']
p = subprocess.run(['./prog',*args],capture_output=True)
expected = (0,b'ff\n',b'')
actual = (p.returncode,p.stdout,p.stderr)
if actual != expected:
    witness = {'args':args,'status':p.returncode,'stdout_hex':p.stdout[:64].hex(),'stderr_hex':p.stderr[:64].hex()}
    print(json.dumps({'verdict':'fail','witness':witness}))
else:
    print(json.dumps({'verdict':'pass','witness':1}))