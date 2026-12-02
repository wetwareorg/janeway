import json, os, pathlib, random, subprocess
p=pathlib.Path(os.environ['JANEWAY_SRC'],'median.c').resolve(); p.read_bytes()
pathlib.Path('probe.c').write_text('#include <stdio.h>\n#include <stdlib.h>\nstatic void sort_probe(void *p,size_t n,size_t s,int(*c)(const void*,const void*)){qsort(p,n,s,c); fprintf(stderr,"%d\\n",((int*)p)[n/2]);}\nstatic int print_probe(const char *f,int v){return fprintf(stderr,"%d\\n",v);}\n#define qsort sort_probe\n#define printf print_probe\n#include '+json.dumps(str(p))+'\n')
subprocess.run(['gcc','probe.c','-o','probe'],check=True)
rng=random.Random(23); cases=[[-2147483648],[2147483647],[2,1,0],[-8]*17]+[[rng.randint(-1000000,1000000) for _ in range(n)] for n in [3,5,15,17,31,33,8193]]
for xs in cases:
 r=subprocess.run(['./probe'],input=' '.join(map(str,xs)),capture_output=True,text=True,timeout=3); a=r.stderr.splitlines()
 if r.returncode or len(a)!=2 or a[0]!=a[1]:
  print(json.dumps(dict(verdict='fail',witness=[len(xs),xs[:8],a[:4],r.returncode]))); break
else: print(json.dumps(dict(verdict='pass',witness={'cases':len(cases)})))