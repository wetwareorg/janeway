import os, subprocess, json

src = os.path.join(os.environ['JANEWAY_SRC'], 'median.c')
assert os.path.isfile(src)
subprocess.run(['gcc', '-std=c17', '-O0', '-g', src, '-o', './median'], check=True)

cases = [
    ('0', '0\n'),
    ('-0', '0\n'),
    ('+42', '42\n'),
    ('0007', '7\n'),
    ('2147483647', '2147483647\n'),
    ('-2147483648', '-2147483648\n'),
    ('  -999  trailing', '-999\n'),
]

for raw, exp in cases:
    p = subprocess.run(['./median'], input=raw.encode(), capture_output=True, timeout=5)
    got = p.stdout.decode('latin1')
    if p.returncode != 0 or got != exp:
        print(json.dumps({'verdict': 'fail', 'witness': {'input': raw, 'rc': p.returncode, 'got': got, 'expected': exp}}))
        raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': len(cases)}))
