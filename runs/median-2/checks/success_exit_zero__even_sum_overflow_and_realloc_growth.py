import os, subprocess, json

src = os.path.join(os.environ['JANEWAY_SRC'], 'median.c')
assert os.path.isfile(src)
subprocess.run(['gcc', '-std=c17', '-O0', '-g', src, '-o', './median'], check=True)

tests = [
    '42',
    '1 2',
    '2147483647 2147483647',
    '-2147483648 -2147483648',
    ' '.join(str(i) for i in range(16)),
    ' '.join(str(i) for i in range(17)),
    ' '.join(str(i) for i in range(33)),
    ' '.join(str((i * 17) % 100 - 50) for i in range(500)),
]

for t in tests:
    p = subprocess.run(['./median'], input=t.encode(), capture_output=True, timeout=5)
    if p.returncode != 0:
        print(json.dumps({'verdict': 'fail', 'witness': {'input': t[:80], 'rc': p.returncode}}))
        raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': len(tests)}))
