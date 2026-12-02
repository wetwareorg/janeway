import os, pathlib, subprocess, json
src = pathlib.Path(os.environ['JANEWAY_SRC']) / 'itoa.c'
subprocess.run(['gcc','-O2',str(src),'-o','probe'],check=True)
with open('out','wb') as f:
    p=subprocess.run(['./probe','16junk','255junk'],stdout=f,stderr=subprocess.PIPE,timeout=3)
out=pathlib.Path('out').read_bytes()
print(json.dumps({'verdict':'pass' if out==b'ff\n' else 'fail','witness':{'args':['16junk','255junk'],'stdout':repr(out[:100]),'status':p.returncode}}))