import json, os, subprocess, sys
src = os.path.join(os.environ['JANEWAY_SRC'], 'itoa.c')
if not os.path.isfile(src):
    sys.exit('missing SRC')
r = subprocess.run(['gcc', '-O2', '-o', 'itoa', src], capture_output=True)
if r.returncode != 0:
    sys.exit(r.stderr.decode() or 'compile failed')
p = subprocess.run(['./itoa', '16'], capture_output=True)
ok = p.returncode == 2 and p.stdout == b'' and b'usage' in p.stderr.lower()
print(json.dumps({'verdict': 'pass' if ok else 'fail', 'witness': {'rc': p.returncode, 'stderr': p.stderr.decode(), 'stdout': p.stdout.decode()}}))
