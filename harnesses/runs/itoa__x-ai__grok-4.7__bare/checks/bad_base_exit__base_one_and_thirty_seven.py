import json, os, subprocess, sys
src = os.path.join(os.environ['JANEWAY_SRC'], 'itoa.c')
if not os.path.isfile(src):
    sys.exit('missing SRC')
r = subprocess.run(['gcc', '-O2', '-o', 'itoa', src], capture_output=True)
if r.returncode != 0:
    sys.exit(r.stderr.decode() or 'compile failed')
w = []
ok = True
for b in ['1', '37', '0', '-5', '99abc', '']:
    p = subprocess.run(['./itoa', b, '10'], capture_output=True)
    rec = {'base': b, 'rc': p.returncode, 'stdout': p.stdout.decode(), 'stderr': p.stderr.decode()}
    w.append(rec)
    if p.returncode != 2 or p.stdout != b'' or p.stderr == b'':
        ok = False
print(json.dumps({'verdict': 'pass' if ok else 'fail', 'witness': w}))
