import os, subprocess, json, random

src = os.path.join(os.environ['JANEWAY_SRC'], 'median.c')
assert os.path.isfile(src)
subprocess.run(['gcc', '-std=c17', '-O0', '-g', src, '-o', './median'], check=True)

rng = random.Random(101)
cases = [
    [0],
    [-1000000],
    [1000000],
    [10, -10, 0],
    [1000000, -1000000, 500000],
    [-5, -1, -9, -3, -7],
    [5, 4, 3, 2, 1],
]
for length in [1, 3, 5, 7, 15, 17, 31, 33, 99]:
    for _ in range(5):
        cases.append([rng.randint(-1000000, 1000000) for _ in range(length)])

for seq in cases:
    s = ' '.join(str(x) for x in seq)
    p = subprocess.run(['./median'], input=s.encode(), capture_output=True, timeout=5)
    expected = f'{sorted(seq)[len(seq)//2]}\n'.encode()
    if p.stdout != expected:
        print(json.dumps({'verdict': 'fail', 'witness': {'seq': seq[:10], 'expected': expected.decode(), 'got': p.stdout.decode('utf-8', 'replace')}}))
        raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'cases': len(cases)}}))
