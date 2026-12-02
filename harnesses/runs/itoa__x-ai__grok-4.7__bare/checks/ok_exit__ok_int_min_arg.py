import json, os, subprocess, sys
src = os.path.join(os.environ['JANEWAY_SRC'], 'itoa.c')
if not os.path.isfile(src):
    sys.exit('missing SRC')
r = subprocess.run(['gcc', '-O2', '-o', 'itoa', src], capture_output=True)
if r.returncode != 0:
    sys.exit(r.stderr.decode() or 'compile failed')
try:
    p = subprocess.run(['./itoa', '10', '-2147483648'], capture_output=True, timeout=2)
except subprocess.TimeoutExpired as e:
    print(json.dumps({'verdict': 'fail', 'witness': {'event': 'timeout', 'arg': '-2147483648'}}))
    sys.exit(0)
ok = p.returncode == 0
print(json.dumps({'verdict': 'pass' if ok else 'fail', 'witness': {'rc': p.returncode, 'stdout': p.stdout.decode(errors='replace'), 'stderr': p.stderr.decode(errors='replace')}}))
