import ctypes, itertools, json, os, pathlib, random, subprocess
p=pathlib.Path(os.environ['JANEWAY_SRC'],'median.c').resolve(); p.read_bytes()
pathlib.Path('probe.c').write_text('#include <limits.h>\n#define main median_main\n#include '+json.dumps(str(p))+'\n#undef main\nint test_cmp(int a,int b){return cmp(&a,&b);}\nint low(void){return INT_MIN;}\nint high(void){return INT_MAX;}\n')
subprocess.run(['gcc','-shared','-fPIC','probe.c','-o','probe.so'],check=True)
lib=ctypes.CDLL(str(pathlib.Path('probe.so').resolve())); lib.test_cmp.argtypes=[ctypes.c_int,ctypes.c_int]; lo,hi=lib.low(),lib.high(); rng=random.Random(19); edge=[lo,lo+1,-2,-1,0,1,2,hi-1,hi]; tested=0
for a,b in itertools.chain(itertools.product(edge,repeat=2),((rng.randint(lo,hi),rng.randint(lo,hi)) for _ in range(20000))):
 if not lo<=a-b<=hi: continue
 tested+=1; got=lib.test_cmp(a,b)
 if got!=a-b:
  print(json.dumps(dict(verdict='fail',witness=[a,b,got,a-b]))); break
else: print(json.dumps(dict(verdict='pass',witness={'pairs':tested})))