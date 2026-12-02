import json, os, pathlib, subprocess
p=pathlib.Path(os.environ['JANEWAY_SRC'],'median.c'); subprocess.run(['gcc','-fsanitize=signed-integer-overflow','-fno-sanitize-recover=all',str(p),'-o','median'],check=True)
cases=[[2147483647]*2,[-2147483648]*2,[2147483646,2147483647],[-2147483648,-2147483647],[1073741824]*18,[-1073741825]*34]
for xs in cases:
 r=subprocess.run(['./median'],input=' '.join(map(str,xs)),text=True,capture_output=True,timeout=3)
 if 'signed integer overflow' not in r.stderr:
  print(json.dumps(dict(verdict='fail',witness=[len(xs),xs[:2],r.stdout[:80],r.stderr[:200]]))); break
else: print(json.dumps(dict(verdict='pass',witness={'isolated_overflow_cases':len(cases)})))