import os, subprocess, json, random

src_dir = os.environ['JANEWAY_SRC']
c_file = os.path.join(src_dir, 'median.c')
if not os.path.isfile(c_file):
    raise FileNotFoundError(c_file)

subprocess.run(['gcc', '-O2', '-o', 'median', c_file], check=True)

LO, HI = -1073741823, 1073741823
rng = random.Random(42)

tests = [
    [LO],
    [HI],
    [HI, LO, HI],
    [LO, HI, LO],
    [HI, 0, LO],
    [0, HI, LO, -1, 1],
    list(range(17, 0, -1)),
]
for _ in range(100):
    n = rng.choice([1, 3, 5, 15, 17, 31, 33, 65])
    arr = [rng.choice([LO, HI, 0, -1, 1, rng.randint(LO, HI)]) for _ in range(n)]
    tests.append(arr)

for arr in tests:
    inp = (' '.join(map(str, arr))).encode()
    res = subprocess.run(['./median'], input=inp, capture_output=True)
    expected = f'{sorted(arr)[len(arr)//2]}\n'.encode()
    if res.stdout != expected:
        print(json.dumps({'verdict': 'fail', 'witness': {'input': arr[:20], 'got': res.stdout.decode('latin1'), 'expected': expected.decode()}}))
        raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'num_tests': len(tests)}}))
