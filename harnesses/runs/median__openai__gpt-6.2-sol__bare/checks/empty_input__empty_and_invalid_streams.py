import json, os, pathlib, subprocess
p=pathlib.Path(os.environ['JANEWAY_SRC'],'median.c'); subprocess.run(['gcc',str(p),'-o','median'],check=True)
cases=['',' \t\n'*4096,'x 123','+ 7','−1 4','\x00 5','💡 9']
for s in cases:
 r=subprocess.run(['./median'],input=s.encode(),capture_output=True,timeout=2)
 if (r.returncode,r.stdout,r.stderr)!=(1,b'',b'median: no input\n'):
  print(json.dumps(dict(verdict='fail',witness=[s[:40],r.returncode,repr(r.stdout[:80]),repr(r.stderr[:80])]))); break
else: print(json.dumps(dict(verdict='pass',witness={'cases':len(cases)})))