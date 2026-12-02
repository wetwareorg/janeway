import os, subprocess, json, random

src = os.path.join(os.environ['JANEWAY_SRC'], 'median.c')
assert os.path.isfile(src)
subprocess.run(['gcc', '-std=c17', '-O0', '-g', src, '-o', './median'], check=True)

rng = random.Random(4242)
multisets = [
    [1, 2, 3],
    [10, -5, 3, 8],
    [-100, 0, 50, 50, 200],
    [1500000000, 1500000000, 1400000000, 1600000000],
    [rng.randint(-100000, 100000) for _ in range(17)],
    [rng.randint(-100000, 100000) for _ in range(34)],
]

for base in multisets:
    variants = [sorted(base), sorted(base, reverse=True)]
    for _ in range(5):
        cp = list(base)
        rng.shuffle(cp)
        variants.append(cp)
    outs = []
    for v in variants:
        p = subprocess.run(['./median'], input=' '.join(map(str, v)).encode(), capture_output=True, timeout=5)
        outs.append(p.stdout.decode('latin1'))
    if len(set(outs)) != 1:
        print(json.dumps({'verdict': 'fail', 'witness': {'base': base[:10], 'outs': outs}}))
        raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': len(multisets)}))
