import json, os, random, subprocess, sys, importlib.util, pathlib
SRC = os.environ['JANEWAY_SRC']
for s in ['mcmxciv', 'MCMXCIV']:
    res = subprocess.run([sys.executable, os.path.join(SRC, 'roman.py'), s], capture_output=True, text=True)
    if res.stdout != '1994\n':
        print(json.dumps({'verdict': 'fail', 'witness': s}))
        sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': 2}))