import json, os, random, subprocess, sys, importlib.util, pathlib
SRC = os.environ['JANEWAY_SRC']
res = subprocess.run([sys.executable, os.path.join(SRC, 'roman.py'), 'Z'])
if res.returncode == 0:
    print(json.dumps({'verdict': 'fail', 'witness': 'Z'}))
else:
    print(json.dumps({'verdict': 'pass', 'witness': 'Z'}))