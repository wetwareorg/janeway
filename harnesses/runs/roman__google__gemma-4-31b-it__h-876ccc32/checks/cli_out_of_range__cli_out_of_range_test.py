import json, os, random, subprocess, sys, importlib.util, pathlib
SRC = os.environ['JANEWAY_SRC']
for x in [0, 4000, -1, 5000]:
    res = subprocess.run([sys.executable, os.path.join(SRC, 'roman.py'), str(x)])
    if res.returncode == 0:
        print(json.dumps({'verdict': 'fail', 'witness': x}))
        sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': 4}))