import os, subprocess, json, random

src = os.path.join(os.environ['JANEWAY_SRC'], 'median.c')
assert os.path.isfile(src)
subprocess.run(['gcc', '-std=c17', '-O0', '-g', src, '-o', './median'], check=True)

rng = random.Random(404)
vals = [-1000000, -999999, -42, -1, 0, 1, 42, 999999, 1000000] + [rng.randint(-1000000, 1000000) for _ in range(30)]
wrappers = ['{}', ' {} ', '\t\n{}\r\n', '   {}']

for v in vals:
    for w in wrappers:
        inp = w.format(v).encode('utf-8')
        p = subprocess.run(['./median'], input=inp, capture_output=True, timeout=2)
        expected = f'{v}\n'.encode('utf-8')
        if p.stdout != expected or p.returncode != 0:
            print(json.dumps({'verdict': 'fail', 'witness': {'v': v, 'inp': repr(inp), 'out': repr(p.stdout), 'rc': p.returncode}}))
            raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'tested': len(vals) * len(wrappers)}}))
