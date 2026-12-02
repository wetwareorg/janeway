import json, os, random, subprocess, sys
src = os.path.join(os.environ['JANEWAY_SRC'], 'itoa.c')
if not os.path.isfile(src):
    sys.exit('missing SRC')
r = subprocess.run(['gcc', '-O2', '-o', 'itoa', src], capture_output=True)
if r.returncode != 0:
    sys.exit(r.stderr.decode() or 'compile failed')
rng = random.Random(0)\ndigits = '0123456789abcdefghijklmnopqrstuvwxyz'\n\ndef parse(s, b):\n    neg = s.startswith('-')\n    t = s[1:] if neg else s\n    n = 0\n    for c in t:\n        n = n * b + digits.index(c)\n    return -n if neg else n\n\nbad = None\nfor b in range(2, 37):\n    nums = [0, 1, -1, b, -b, 2147483647, -2147483647]\n    nums += [rng.randint(-100000, 100000) for _ in range(5)]\n    p = subprocess.run(['./itoa', str(b)] + [str(n) for n in nums], capture_output=True, timeout=5)\n    lines = p.stdout.decode().splitlines()\n    if p.returncode != 0 or len(lines) != len(nums):\n        bad = {'b': b, 'rc': p.returncode, 'nout': len(lines)}\n        break\n    for n, line in zip(nums, lines):\n        try:\n            got = parse(line, b)\n        except Exception as e:\n            bad = {'n': n, 'b': b, 'line': line, 'err': str(e)}\n            break\n        if got != n:\n            bad = {'n': n, 'b': b, 'line': line, 'got': got}\n            break\n    if bad:\n        break\nprint(json.dumps({'verdict': 'fail' if bad else 'pass', 'witness': bad or {'seed': 0}}))
