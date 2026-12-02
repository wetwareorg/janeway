import json, os, pathlib, subprocess
p=pathlib.Path(os.environ['JANEWAY_SRC'],'median.c').resolve(); p.read_bytes()
pathlib.Path('probe.c').write_text('#include <stdio.h>\n#include <stdlib.h>\nstatic void *probe_malloc(size_t n){fprintf(stderr,"alloc %zu %zu\\n",n,16*sizeof(int)); return malloc(n);}\n#define malloc probe_malloc\n#include '+json.dumps(str(p))+'\n')
subprocess.run(['gcc','probe.c','-o','probe'],check=True)
r=subprocess.run(['./probe'],input=b'',capture_output=True,timeout=2)
a=[list(map(int,l.split()[1:])) for l in r.stderr.splitlines() if l.startswith(b'alloc ')]
print(json.dumps(dict(verdict='pass' if a and a[0][0]==a[0][1] else 'fail',witness=a[:1])))