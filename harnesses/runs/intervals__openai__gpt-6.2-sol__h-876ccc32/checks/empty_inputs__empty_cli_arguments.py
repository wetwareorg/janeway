import json, os, subprocess, pathlib
SRC = os.environ['JANEWAY_SRC']
p = pathlib.Path(SRC) / 'intervals.js'
assert p.is_file()
for args in ([], ['']):
    r = subprocess.run(['node', str(p), *args], capture_output=True, timeout=5)
    if r.stdout != b'[]\n':
        print(json.dumps({'verdict':'fail','witness':{'args':args,'stdout':repr(r.stdout[:120]),'status':r.returncode}}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':2}))