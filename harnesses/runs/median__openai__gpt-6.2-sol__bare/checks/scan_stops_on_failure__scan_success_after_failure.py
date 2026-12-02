import json, os, pathlib, subprocess
p=pathlib.Path(os.environ['JANEWAY_SRC'],'median.c').resolve(); p.read_bytes()
pathlib.Path('probe.c').write_text('#include <stdio.h>\n#include <stdarg.h>\n#define scanf probe_scan\n#define main median_main\n#include '+json.dumps(str(p))+'\n#undef main\nstatic int calls, failure;\nint probe_scan(const char *fmt,...){va_list ap; va_start(ap,fmt); int *v=va_arg(ap,int*); va_end(ap); *v=++calls==1?7:101; return calls==2?failure:1;}\nint main(int argc,char **argv){failure=atoi(argv[1]); int r=median_main(); fprintf(stderr,"%d %d",calls,r); return 0;}\n'.replace('return calls==2?failure:1','return calls==2?failure:calls>3?0:1'))
subprocess.run(['gcc','probe.c','-o','probe'],check=True)
for f in [-1,0,2]:
 r=subprocess.run(['./probe',str(f)],capture_output=True,text=True,check=True)
 if (r.stdout,r.stderr)!=('7\n','2 0'):
  print(json.dumps(dict(verdict='fail',witness=[f,r.stdout[:80],r.stderr[:80]]))); break
else: print(json.dumps(dict(verdict='pass',witness=[-1,0,2])))