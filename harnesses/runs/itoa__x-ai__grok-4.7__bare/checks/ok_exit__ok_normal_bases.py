import json, os, subprocess, sys
src = os.path.join(os.environ['JANEWAY_SRC'], 'itoa.c')
if not os.path.isfile(src):
    sys.exit('missing SRC')
r = subprocess.run(['gcc', '-O2', '-o', 'itoa', src], capture_output=True)
if r.returncode != 0:
    sys.exit(r.stderr.decode() or 'compile failed')
w = []
ok = True
for b in ['2', '10', '36']:
    p = subprocess.run(['./itoa', b, '42', '-7'], capture_output=True)
    w.append({'base': b, 'rc': p.returncode})
    if p.returncode != 0:
        ok = False
print(json.dumps({'verdict': 'pass' if ok else 'fail', 'witness': w}))
