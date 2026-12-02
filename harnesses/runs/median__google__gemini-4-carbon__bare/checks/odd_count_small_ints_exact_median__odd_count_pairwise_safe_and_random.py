import os, subprocess, json, random

src_dir = os.environ['JANEWAY_SRC']
c_file = os.path.join(src_dir, 'median.c')
if not os.path.isfile(c_file):
    raise FileNotFoundError(c_file)

subprocess.run(['gcc', '-O2', '-o', 'median', c_file], check=True)

rng = random.Random(42)
tests = [
    [0],
    [-999999999, 0, 999999999],
    [2147483647, 1500000000, 1800000000],
    [-2147483648, -1500000000, -2000000000],
]
for length in [1, 3, 5, 15, 17, 31, 33, 101, 513]:
    for _ in range(10):
        tests.append([rng.randint(-999999999, 999999999) for _ in range(length)])

for arr in tests:
    inp = (' '.join(map(str, arr)) + '\n').encode()
    p = subprocess.run(['./median'], input=inp, capture_output=True)
    expected = f'{sorted(arr)[len(arr)//2]}\n'.encode()
    if p.returncode != 0 or p.stdout != expected:
        print(json.dumps({
            'verdict': 'fail',
            'witness': {
                'input': arr[:20],
                'expected': expected.decode(),
                'got': p.stdout.decode('latin1')
            }
        }))
        raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': f'verified {len(tests)} odd-length arrays'}))
