import json, os, subprocess
SRC = os.environ['JANEWAY_SRC']
source = os.path.join(SRC,'median.c')
subprocess.run(['gcc','-O2','-o','prog',source],check=True)
data = b'3-1'
p = subprocess.run(['./prog'],input=data,capture_output=True,timeout=2)
expected = b'1\n'
if (p.stdout,p.returncode) != (expected,0):
    witness = {'input':data.decode(),'out':repr(p.stdout[:80]),'status':p.returncode}
    print(json.dumps({'verdict':'fail','witness':witness}))
else:
    print(json.dumps({'verdict':'pass','witness':1}))