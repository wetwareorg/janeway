import os, subprocess, json, random

src = os.path.join(os.environ['JANEWAY_SRC'], 'median.c')
assert os.path.isfile(src)
subprocess.run(['gcc', '-std=c17', '-O0', '-g', src, '-o', './median'], check=True)

rng = random.Random(42)
for length in [1, 2, 3, 15, 16, 17, 31, 32, 33, 64, 65, 500]:
    seq = [rng.randint(-1000000, 1000000) for _ in range(length)]
    text = ' '.join(str(x) for x in seq)
    p = subprocess.run(['./median'], input=text.encode(), capture_output=True, timeout=5)
    if p.returncode != 0 or p.stderr != b'':
        print(json.dumps({'verdict': 'fail', 'witness': {'len': length, 'rc': p.returncode, 'err': p.stderr.decode('utf-8', 'replace')}}))
        raise SystemExit(0)

for special in ['0', '-1000000', '1000000', '+42 -0 0007']:
    p = subprocess.run(['./median'], input=special.encode(), capture_output=True, timeout=5)
    if p.returncode != 0 or p.stderr != b'':
        print(json.dumps({'verdict': 'fail', 'witness': {'special': special, 'rc': p.returncode, 'err': p.stderr.decode('utf-8', 'replace')}}))
        raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'tested_lengths': 12}}))
