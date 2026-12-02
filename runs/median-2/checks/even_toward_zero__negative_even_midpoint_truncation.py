import os, subprocess, json

src = os.path.join(os.environ['JANEWAY_SRC'], 'median.c')
assert os.path.isfile(src)
subprocess.run(['gcc', '-std=c17', '-O0', '-g', src, '-o', './median'], check=True)

cases = [
    ('-3 -2', '-2\n'),
    ('-2 -3', '-2\n'),
    ('-100 -3 -2 100', '-2\n'),
    ('50 -2 -3 -50', '-2\n'),
    ('-1 0', '0\n'),
    ('-5 -4', '-4\n'),
]
for inp, exp in cases:
    p = subprocess.run(['./median'], input=inp.encode(), capture_output=True, timeout=5)
    got = p.stdout.decode('latin1')
    if p.returncode != 0 or got != exp:
        print(json.dumps({'verdict': 'fail', 'witness': {'input': inp, 'rc': p.returncode, 'got': got, 'expected': exp}}))
        raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': len(cases)}))
