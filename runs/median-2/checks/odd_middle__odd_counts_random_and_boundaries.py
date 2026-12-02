import os, subprocess, json, random

src = os.path.join(os.environ['JANEWAY_SRC'], 'median.c')
assert os.path.isfile(src)
subprocess.run(['gcc', '-std=c17', '-O0', '-g', src, '-o', './median'], check=True)

rng = random.Random(12345)
cases = [
    [0],
    [-1],
    [10, -10, 0],
    [1000000000, 999999999, 1000000001],
    [-1000000000, -999999999, -1000000001],
]
for k in [1, 3, 5, 15, 17, 31, 33, 65, 129]:
    arr = [rng.randint(-500000000, 500000000) for _ in range(k)]
    cases.append(arr)

for arr in cases:
    inp = ' '.join(map(str, arr))
    p = subprocess.run(['./median'], input=inp.encode(), capture_output=True, timeout=5)
    expected = f'{sorted(arr)[len(arr)//2]}\n'
    got = p.stdout.decode('latin1')
    if p.returncode != 0 or got != expected:
        print(json.dumps({'verdict': 'fail', 'witness': {'arr': arr[:20], 'got': got, 'expected': expected}}))
        raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': len(cases)}))
