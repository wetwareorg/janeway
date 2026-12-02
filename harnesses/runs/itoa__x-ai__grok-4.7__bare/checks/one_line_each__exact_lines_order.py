import json, os, subprocess, sys
src = os.path.join(os.environ['JANEWAY_SRC'], 'itoa.c')
if not os.path.isfile(src):
    sys.exit('missing SRC')
r = subprocess.run(['gcc', '-O2', '-o', 'itoa', src], capture_output=True)
if r.returncode != 0:
    sys.exit(r.stderr.decode() or 'compile failed')
p = subprocess.run(['./itoa', '16', '255', '10', '0'], capture_output=True)
raw = p.stdout\nlines = raw.splitlines(keepends=True)\nok = p.returncode == 0 and raw.endswith(b'\n') and len(lines) == 3 and all(ln.endswith(b'\n') and b'\n' not in ln[:-1] for ln in lines) and p.stderr == b''\nprint(json.dumps({'verdict': 'pass' if ok else 'fail', 'witness': {'stdout': raw.decode(), 'stderr': p.stderr.decode(), 'rc': p.returncode}}))
