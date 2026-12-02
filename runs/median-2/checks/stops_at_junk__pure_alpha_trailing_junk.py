import os, subprocess, json

src = os.path.join(os.environ['JANEWAY_SRC'], 'median.c')
assert os.path.isfile(src)
subprocess.run(['gcc', '-std=c17', '-O0', '-g', src, '-o', './median'], check=True)

cases = [
    ('10 20 30 stop 1000 2000 3000', '10 20 30'),
    ('5 ! 99 99 99', '5'),
    ('stop 1 2 3', ''),
]
for full_in, pref_in in cases:
    p1 = subprocess.run(['./median'], input=full_in.encode(), capture_output=True, timeout=5)
    p2 = subprocess.run(['./median'], input=pref_in.encode(), capture_output=True, timeout=5)
    if (p1.returncode, p1.stdout, p1.stderr) != (p2.returncode, p2.stdout, p2.stderr):
        print(json.dumps({'verdict': 'fail', 'witness': {'input': full_in, 'got': p1.stdout.decode('latin1'), 'expected': p2.stdout.decode('latin1')}}))
        raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': len(cases)}))
