import json, os, subprocess, sys
src = os.path.join(os.environ['JANEWAY_SRC'], 'itoa.c')
if not os.path.isfile(src):
    sys.exit('missing SRC')
r = subprocess.run(['gcc', '-O2', '-o', 'itoa', src], capture_output=True)
if r.returncode != 0:
    sys.exit(r.stderr.decode() or 'compile failed')
w = []
ok = True
for b in ['0', '1', '37', '100']:
    p = subprocess.run(['./itoa', b, '3'], capture_output=True)
    w.append({'b': b, 'rc': p.returncode, 'err': p.stderr.decode()})
    if p.returncode != 2 or b'base' not in p.stderr.decode():
        ok = False
print(json.dumps({'verdict': 'pass' if ok else 'fail', 'witness': w}))
