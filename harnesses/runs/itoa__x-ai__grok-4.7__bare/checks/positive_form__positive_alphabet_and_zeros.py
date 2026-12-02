import json, os, subprocess, sys
src = os.path.join(os.environ['JANEWAY_SRC'], 'itoa.c')
if not os.path.isfile(src):
    sys.exit('missing SRC')
r = subprocess.run(['gcc', '-O2', '-o', 'itoa', src], capture_output=True)
if r.returncode != 0:
    sys.exit(r.stderr.decode() or 'compile failed')
digits = '0123456789abcdefghijklmnopqrstuvwxyz'\n\ndef ref(n, b):\n    s = ''\n    while n:\n        s = digits[n % b] + s\n        n //= b\n    return s or '0'\n\nbad = None\nfor b in (2, 10, 16, 36):\n    nums = [1, b, b*b, 35, 255, 2147483647]\n    p = subprocess.run(['./itoa', str(b)] + [str(n) for n in nums], capture_output=True, timeout=5)\n    lines = p.stdout.decode().splitlines()\n    if p.returncode != 0 or len(lines) != len(nums):\n        bad = {'b': b, 'rc': p.returncode, 'out': p.stdout.decode()}\n        break\n    for n, line in zip(nums, lines):\n        exp = ref(n, b)\n        if line != exp or line[0] == '-' or (len(line) > 1 and line[0] == '0') or any(c not in digits[:b] for c in line):\n            bad = {'n': n, 'b': b, 'got': line, 'exp': exp}\n            break\n    if bad:\n        break\nprint(json.dumps({'verdict': 'fail' if bad else 'pass', 'witness': bad or {'tried': 'powers and INT_MAX'}}))
