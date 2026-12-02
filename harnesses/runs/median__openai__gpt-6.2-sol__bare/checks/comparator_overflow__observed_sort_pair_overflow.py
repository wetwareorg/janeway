import json, os, pathlib, re, subprocess
p=pathlib.Path(os.environ['JANEWAY_SRC'],'median.c').resolve(); p.read_bytes()
pathlib.Path('probe.c').write_text('#include <stdio.h>\n#include <stdlib.h>\nstatic int (*saved)(const void*,const void*);\nstatic int trace(const void*a,const void*b){fprintf(stderr,"pair %d %d\\n",*(const int*)a,*(const int*)b); return saved(a,b);}\nstatic void sort_probe(void *p,size_t n,size_t s,int(*c)(const void*,const void*)){saved=c; qsort(p,n,s,trace);}\n#define qsort sort_probe\n#include '+json.dumps(str(p))+'\n')
subprocess.run(['gcc','-fsanitize=signed-integer-overflow','-fno-sanitize-recover=all','probe.c','-o','probe'],check=True)
lo,hi=-(2**31),2**31-1; seen=0
for xs in [[lo,hi],[hi,lo],[lo,0],[0,lo],[hi,-1],[-1,hi],[lo,0,hi]]:
 r=subprocess.run(['./probe'],input=' '.join(map(str,xs)),text=True,capture_output=True,timeout=2)
 pairs=[tuple(map(int,m)) for m in re.findall(r'^pair (-?\d+) (-?\d+)$',r.stderr,re.M)]
 if any(not lo<=a-b<=hi for a,b in pairs):
  seen+=1
  if 'signed integer overflow' not in r.stderr:
   print(json.dumps(dict(verdict='fail',witness=[xs,pairs,r.stderr[:200]]))); break
else:
 assert seen
 print(json.dumps(dict(verdict='pass',witness={'overflowing_runs':seen})))