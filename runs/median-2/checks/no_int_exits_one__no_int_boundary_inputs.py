import os, subprocess, json

src = os.path.join(os.environ['JANEWAY_SRC'], 'median.c')
assert os.path.isfile(src)
subprocess.run(['gcc', '-std=c17', '-O0', '-g', src, '-o', './median'], check=True)

cases = [
    b'',
    b'   \t\n\r  ',
    b'abc',
    b'-',
    b'+',
    b'-abc',
    b'+xyz 1 2 3',
    b'.5',
    b'\x00123',
    b'hello 42',
]

for c in cases:
    p = subprocess.run(['./median'], input=c, capture_output=True, timeout=5)
    if p.returncode != 1 or p.stderr != b'median: no input\n':
        print(json.dumps({'verdict': 'fail', 'witness': {'input': c.decode('latin1'), 'rc': p.returncode, 'stderr': p.stderr.decode('latin1')}}))
        raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': len(cases)}))
