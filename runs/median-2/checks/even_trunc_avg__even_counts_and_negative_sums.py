import os, subprocess, json, random

src = os.path.join(os.environ['JANEWAY_SRC'], 'median.c')
assert os.path.isfile(src)
subprocess.run(['gcc', '-std=c17', '-O0', '-g', src, '-o', './median'], check=True)

def c_div2(s):
    return int(s / 2) if s >= 0 else -((-s) // 2)

rng = random.Random(67890)
cases = [
    [-3, -2],
    [-1, 0],
    [-5, 2],
    [1, 2],
    [1000000000, 1000000001],
    [-1000000000, -1000000001],
]
for k in [2, 4, 16, 18, 32, 34, 64, 100]:
    cases.append([rng.randint(-400000000, 400000000) for _ in range(k)])

for arr in cases:
    inp = ' '.join(map(str, arr))
    p = subprocess.run(['./median'], input=inp.encode(), capture_output=True, timeout=5)
    s = sorted(arr)
    m = len(s) // 2
    tot = s[m - 1] + s[m]
    q = tot // 2 if tot >= 0 else -((-tot) // 2)
    expected = f'{q}\n'
    got = p.stdout.decode('latin1')
    if p.returncode != 0 or got != expected:
        print(json.dumps({'verdict': 'fail', 'witness': {'arr': arr[:20], 'got': got, 'expected': expected}}))
        raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': len(cases)}))
