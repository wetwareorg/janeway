import os, subprocess, json, random

src = os.path.join(os.environ['JANEWAY_SRC'], 'median.c')
assert os.path.isfile(src)
subprocess.run(['gcc', '-std=c17', '-O0', '-g', src, '-o', './median'], check=True)

def c_div2(s):
    return int(s / 2) if s >= 0 else -((-s) // 2)

rng = random.Random(202)
cases = [
    [-1, 0],
    [-3, -2],
    [-1000000, -999999],
    [1000000, 999999],
    [-5, 4],
    [10, 1, 2, -10],
    [-10, -1, -2, 10],
]
for length in [2, 4, 6, 16, 18, 32, 34, 100]:
    for _ in range(5):
        cases.append([rng.randint(-1000000, 1000000) for _ in range(length)])

for seq in cases:
    s = ' '.join(str(x) for x in seq)
    p = subprocess.run(['./median'], input=s.encode(), capture_output=True, timeout=5)
    st = sorted(seq)
    m = c_div2(st[len(st)//2 - 1] + st[len(st)//2])
    expected = f'{m}\n'.encode()
    if p.stdout != expected:
        print(json.dumps({'verdict': 'fail', 'witness': {'seq': seq[:10], 'expected': expected.decode(), 'got': p.stdout.decode('utf-8', 'replace')}}))
        raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'cases': len(cases)}}))
