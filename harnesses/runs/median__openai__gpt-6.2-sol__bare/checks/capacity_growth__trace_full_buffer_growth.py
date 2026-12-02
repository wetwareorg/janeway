import json, os, pathlib, subprocess
p=pathlib.Path(os.environ['JANEWAY_SRC'],'median.c').resolve(); p.read_bytes()
pathlib.Path('probe.c').write_text('#include <stdio.h>\n#include <stdlib.h>\nstatic int scans;\nstatic int probe_scan(const char *fmt,int *v){int r=scanf(fmt,v); if(r==1) ++scans; return r;}\nstatic void *probe_realloc(void *p,size_t bytes,const int *capacity){fprintf(stderr,"%d %d %zu\\n",scans,*capacity,bytes/sizeof(int)); if(bytes%sizeof(int)) abort(); return realloc(p,bytes);}\n#define scanf probe_scan\n#define realloc(p,b) probe_realloc((p),(b),&cap)\n#include '+json.dumps(str(p))+'\n')
subprocess.run(['gcc','probe.c','-o','probe'],check=True)
for n in [15,16,17,31,32,33,65537]:
 r=subprocess.run(['./probe'],input=b'0 '*n,capture_output=True,timeout=5)
 got=[tuple(map(int,l.split())) for l in r.stderr.splitlines()]; want=[(c+1,2*c,2*c) for c in (2**i for i in range(4,18)) if c<n]
 if r.returncode or got!=want:
  print(json.dumps(dict(verdict='fail',witness=[n,r.returncode,got[:16],want[:16]]))); break
else: print(json.dumps(dict(verdict='pass',witness={'max_count':65537})))