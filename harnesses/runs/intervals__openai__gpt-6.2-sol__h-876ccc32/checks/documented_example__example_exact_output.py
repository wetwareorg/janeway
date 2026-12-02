import json, os, subprocess, pathlib
SRC = os.environ['JANEWAY_SRC']
p = pathlib.Path(SRC) / 'intervals.js'
assert p.is_file()
arg = '[[1,3],[2,6],[8,10]]'
r = subprocess.run(['node', str(p), arg], capture_output=True, timeout=5)
expected = b'[[1,6],[8,10]]\n'
ok = r.returncode == 0 and r.stdout == expected
w = 1 if ok else {'status': r.returncode, 'stdout': repr(r.stdout[:150]), 'stderr': repr(r.stderr[:150])}
print(json.dumps({'verdict': 'pass' if ok else 'fail', 'witness': w}))