import json, os, subprocess
SRC = os.environ['JANEWAY_SRC']
res = subprocess.run(['python3', os.path.join(SRC, 'roman.py'), 'Z'], capture_output=True)
if res.returncode == 1:
    print(json.dumps({'verdict': 'pass', 'witness': res.returncode}))
else:
    print(json.dumps({'verdict': 'fail', 'witness': res.returncode}))