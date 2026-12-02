import os, subprocess, json, random

src_dir = os.environ['JANEWAY_SRC']
c_file = os.path.join(src_dir, 'median.c')
if not os.path.isfile(c_file):
    raise FileNotFoundError(c_file)

subprocess.run(['gcc', '-O2', '-o', 'median', c_file], check=True)

def c_div2(s):
    return int(s / 2) if s >= 0 else -((-s) // 2)

LO, HI = -1073741823, 1073741823
rng = random.Random(99)

tests = [
    [-3, 0],
    [-1, 0],
    [-2, -1],
    [LO, LO],
    [HI, HI],
    [LO, HI],
    [HI, LO, HI, LO],
    [LO, LO + 1],
    [HI - 1, HI],
]
for _ in range(100):
    n = rng.choice([2, 4, 16, 18, 32, 34, 64])
    arr = [rng.choice([LO, HI, -3, -2, -1, 0, 1, 2, rng.randint(LO, HI)]) for _ in range(n)]
    tests.append(arr)

for arr in tests:
    inp = (' '.join(map(str, arr))).encode()
    res = subprocess.run(['./median'], input=inp, capture_output=True)
    s = sorted(arr)
    m = c_div2(s[len(s)//2 - 1] + s[len(s)//2])
    expected = f'{m}\n'.encode()
    if res.stdout != expected:
        print(json.dumps({'verdict': 'fail', 'witness': {'input': arr[:20], 'got': res.stdout.decode('latin1'), 'expected': expected.decode()}}))
        raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'num_tests': len(tests)}}))
