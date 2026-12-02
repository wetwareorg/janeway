import json, os, subprocess, sys
src = os.path.join(os.environ['JANEWAY_SRC'], 'itoa.c')
if not os.path.isfile(src):
    sys.exit('missing SRC')
r = subprocess.run(['gcc', '-O2', '-o', 'itoa', src], capture_output=True)
if r.returncode != 0:
    sys.exit(r.stderr.decode() or 'compile failed')
vals = [-1, -2, -36, -255, -2147483647]\nbad = None\nfor b in (2, 10, 36):\n    for n in vals:\n        pn = subprocess.run(['./itoa', str(b), str(n)], capture_output=True, timeout=5)\n        pa = subprocess.run(['./itoa', str(b), str(abs(n))], capture_output=True, timeout=5)\n        got = pn.stdout.decode().strip()\n        exp = '-' + pa.stdout.decode().strip()\n        if pn.returncode != 0 or got != exp:\n            bad = {'n': n, 'b': b, 'got': got, 'exp': exp, 'rc': pn.returncode}\n            break\n    if bad:\n        break\nprint(json.dumps({'verdict': 'fail' if bad else 'pass', 'witness': bad or {'vals': vals}}))
