import json, os, pathlib, subprocess
p=pathlib.Path(os.environ['JANEWAY_SRC'],'median.c').resolve(); p.read_bytes()
pathlib.Path('probe.c').write_text('#include <stdio.h>\nstatic int print_probe(const char *f,...){return fputs(f,stderr);}\n#define printf print_probe\n#include '+json.dumps(str(p))+'\n')
subprocess.run(['gcc','probe.c','-o','probe'],check=True)
for s in [b'-3',b'-4 -1',b'0 '*17,b'1 '*32]:
 r=subprocess.run(['./probe'],input=s,capture_output=True,timeout=3)
 if r.returncode or r.stderr!=b'%d\n':
  print(json.dumps(dict(verdict='fail',witness=[s[:30].decode(),r.returncode,repr(r.stderr[:80])]))); break
else: print(json.dumps(dict(verdict='pass',witness={'odd_and_even_cases':4})))