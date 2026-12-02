import json, os, random, subprocess, sys, importlib.util, pathlib
SRC = os.environ['JANEWAY_SRC']
res1 = subprocess.run([sys.executable, os.path.join(SRC, 'roman.py'), 'iv'], capture_output=True, text=True)
if res1.stdout != '4\n':
    print(json.dumps({'verdict': 'fail', 'witness': 'iv'}))
    sys.exit(0)
res2 = subprocess.run([sys.executable, os.path.join(SRC, 'roman.py'), '0'])
if res2.returncode == 0:
    print(json.dumps({'verdict': 'fail', 'witness': '0'}))
    sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': 2}))