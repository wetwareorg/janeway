import json, os, subprocess
SRC = os.environ['JANEWAY_SRC']
res = subprocess.run(['python3', os.path.join(SRC, 'roman.py'), '0'], capture_output=True, text=True)
expected = 'roman numerals cover 1..3999'
if res.stderr == expected:
    print(json.dumps({'verdict': 'pass', 'witness': res.stderr}))
else:
    print(json.dumps({'verdict': 'fail', 'witness': res.stderr}))