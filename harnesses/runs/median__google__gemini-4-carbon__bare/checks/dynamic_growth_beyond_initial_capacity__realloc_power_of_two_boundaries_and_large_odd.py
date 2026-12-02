import os, subprocess, json, random

src_dir = os.environ['JANEWAY_SRC']
c_file = os.path.join(src_dir, 'median.c')
if not os.path.isfile(c_file):
    raise FileNotFoundError(c_file)

subprocess.run(['gcc', '-O2', '-o', 'median', c_file], check=True)

rng = random.Random(2024)
for n in [17, 19, 31, 33, 63, 65, 129, 1025, 100001]:
    arr = [rng.randint(-1000000000, 1000000000) for _ in range(n)]
    expected = sorted(arr)[n // 2]
    inp = (' '.join(map(str, arr)) + '\n').encode()
    p = subprocess.run(['./median'], input=inp, capture_output=True)
    if p.returncode != 0 or p.stdout != f'{expected}\n'.encode():
        print(json.dumps({
            'verdict': 'fail',
            'witness': {'n': n, 'expected': expected, 'got': p.stdout.decode('latin1'), 'rc': p.returncode}
        }))
        raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': 'verified odd inputs up to n=100001 across realloc boundaries'}))
