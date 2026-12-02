import json, os, pathlib, random, subprocess
p=pathlib.Path(os.environ['JANEWAY_SRC'],'median.c').resolve(); p.read_bytes()
pathlib.Path('probe.c').write_text('#include <stdio.h>\n#include <stdlib.h>\nstatic void sort_probe(void *p,size_t n,size_t s,int(*c)(const void*,const void*)){qsort(p,n,s,c); int *a=p; fprintf(stderr,"%d %d\\n",a[n/2-1],a[n/2]);}\nstatic int print_probe(const char *f,int v){return fprintf(stderr,"%d\\n",v);}\n#define qsort sort_probe\n#define printf print_probe\n#include '+json.dumps(str(p))+'\n')
subprocess.run(['gcc','probe.c','-o','probe'],check=True)
rng=random.Random(27); cases=[[-2,-1],[-1,0],[0,1],[-2147483648,-0],[1073741823,1073741824],[-1073741824,-1073741824]]+[[rng.randint(-10**8,10**8) for _ in range(n)] for n in [2,4,16,18,32,34,8192]]
for xs in cases:
 r=subprocess.run(['./probe'],input=' '.join(map(str,xs)),capture_output=True,text=True,timeout=3); vals=list(map(int,r.stderr.split())); s=sum(vals[:2]); expected=-(abs(s)//2) if s<0 else s//2
 if r.returncode or len(vals)!=3 or vals[2]!=expected:
  print(json.dumps(dict(verdict='fail',witness=[len(xs),xs[:8],vals[:4],expected,r.returncode]))); break
else: print(json.dumps(dict(verdict='pass',witness={'cases':len(cases)})))