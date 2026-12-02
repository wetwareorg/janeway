import json, os, pathlib, subprocess, sys
SRC = os.environ['JANEWAY_SRC']
script = pathlib.Path(SRC) / 'roman.py'
compile(script.read_bytes(), str(script), 'exec')
p = subprocess.run([sys.executable,str(script)],capture_output=True,timeout=5)
if p.returncode == 0 and not p.stdout and not p.stderr:
    verdict = 'pass'
    witness = 1
else:
    verdict = 'fail'
    witness = {'status':p.returncode,'stdout':repr(p.stdout[:160]),'stderr':repr(p.stderr[:160])}
print(json.dumps({'verdict':verdict,'witness':witness}))