import json, os, pathlib, subprocess
p=pathlib.Path(os.environ['JANEWAY_SRC'],'median.c').resolve(); p.read_bytes()
pathlib.Path('probe.c').write_text('#include <stdio.h>\n#include <stdlib.h>\n#include <string.h>\nstatic void *array; static size_t old_size; static int phase;\nstatic void *alloc_probe(size_t n){old_size=n; return array=malloc(n);}\nstatic void *realloc_probe(void *p,size_t n){void*q=malloc(n); if(!q) abort(); memcpy(q,p,old_size<n?old_size:n); free(p); old_size=n; return array=q;}\nstatic int print_probe(const char *f,...){phase=1; fputs("print\\n",stderr); return EOF;}\nstatic void free_probe(void *p){fprintf(stderr,"free %d %d\\n",phase,p==array); free(p);}\n#define malloc alloc_probe\n#define realloc realloc_probe\n#define printf print_probe\n#define free free_probe\n#include '+json.dumps(str(p))+'\n')
subprocess.run(['gcc','probe.c','-o','probe'],check=True)
for n in [1,2,16,17,32,33,1025]:
 r=subprocess.run(['./probe'],input=b'1 '*n,capture_output=True,timeout=3)
 if (r.returncode,r.stderr)!=(0,b'print\nfree 1 1\n'):
  print(json.dumps(dict(verdict='fail',witness=[n,r.returncode,repr(r.stderr[:100])]))); break
else: print(json.dumps(dict(verdict='pass',witness={'counts':[1,2,16,17,32,33,1025]})))