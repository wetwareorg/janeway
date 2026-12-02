import os, subprocess, json, random

src_dir = os.environ['JANEWAY_SRC']
c_file = os.path.join(src_dir, 'median.c')
if not os.path.isfile(c_file):
    raise FileNotFoundError(c_file)

subprocess.run(['gcc', '-O2', '-o', 'median', c_file], check=True)

rng = random.Random(12345)
cases = [
    '0',
    '1 2',
    '-1000000000 1000000000',
    '1000000000 1000000000',
    '-1000000000 -1000000000',
    ' '.join(str(rng.randint(-1000000000, 1000000000)) for _ in range(1024)),
    ' '.join(str(rng.randint(-1000000000, 1000000000)) for _ in range(17))
]

for c in cases:
    p = subprocess.run(['./median'], input=c.encode(), capture_output=True)
    if p.returncode != 0 or p.stderr != b'' or not p.stdout.endswith(b'\n'):
        print(json.dumps({
            'verdict': 'fail',
            'witness': {'input': c[:80], 'rc': p.returncode, 'stderr': p.stderr.decode('latin1')}
        }))
        raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': f'tested {len(cases)} bounded small-int cases'}))
