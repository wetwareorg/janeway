import os, subprocess, json, random

src_dir = os.environ['JANEWAY_SRC']
c_file = os.path.join(src_dir, 'median.c')
if not os.path.isfile(c_file):
    raise FileNotFoundError(c_file)

subprocess.run(['gcc', '-O2', '-o', 'median', c_file], check=True)

rng = random.Random(99)
base_lists = [
    [-1000000000, 1000000000],
    [-1000000000, 0, 1000000000],
    [-3, -2, 0, 1],
    [1000000000, 1000000000, -1000000000, -1000000000],
]
for n in [2, 4, 16, 17, 32, 65]:
    base_lists.append([rng.randint(-1000000000, 1000000000) for _ in range(n)])

for base in base_lists:
    p_ref = subprocess.run(['./median'], input=' '.join(map(str, base)).encode(), capture_output=True)
    assert p_ref.returncode == 0 and len(p_ref.stdout) > 0
    for _ in range(8):
        perm = list(base)
        rng.shuffle(perm)
        p = subprocess.run(['./median'], input=' '.join(map(str, perm)).encode(), capture_output=True)
        if (p.stdout, p.stderr, p.returncode) != (p_ref.stdout, p_ref.stderr, p_ref.returncode):
            print(json.dumps({
                'verdict': 'fail',
                'witness': {
                    'base': base[:20],
                    'perm': perm[:20],
                    'ref_out': p_ref.stdout.decode('latin1'),
                    'perm_out': p.stdout.decode('latin1')
                }
            }))
            raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': f'tested permutations of {len(base_lists)} lists'}))
