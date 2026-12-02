import json, os, subprocess, sys
src = os.path.join(os.environ['JANEWAY_SRC'], 'itoa.c')
if not os.path.isfile(src):
    sys.exit('missing SRC')
r = subprocess.run(['gcc', '-O2', '-o', 'itoa', src], capture_output=True)
if r.returncode != 0:
    sys.exit(r.stderr.decode() or 'compile failed')
p = subprocess.run(['./itoa', '10', ''], capture_output=True)
lines = p.stdout.splitlines(keepends=True)\nok = p.returncode == 0 and lines == [b'0\n']\nprint(json.dumps({'verdict': 'pass' if ok else 'fail', 'witness': {'stdout': p.stdout.decode(), 'rc': p.returncode}}))
