import os, subprocess, json, random

src_dir = os.environ['JANEWAY_SRC']
c_file = os.path.join(src_dir, 'median.c')
if not os.path.isfile(c_file):
    raise FileNotFoundError(c_file)

subprocess.run(['gcc', '-O2', '-o', 'median', c_file], check=True)

rng = random.Random(31415)
vals = [-2147483648, -2147483647, -1, 0, 1, 2147483646, 2147483647]
vals.extend(rng.randint(-2147483648, 2147483647) for _ in range(50))

for v in vals:
    p = subprocess.run(['./median'], input=str(v).encode(), capture_output=True)
    if p.returncode != 0 or p.stdout != f'{v}\n'.encode():
        print(json.dumps({
            'verdict': 'fail',
            'witness': {'input': v, 'stdout': p.stdout.decode('latin1'), 'rc': p.returncode}
        }))
        raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': f'tested {len(vals)} 32-bit integers including INT_MIN and INT_MAX'}))
