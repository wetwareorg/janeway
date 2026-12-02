import os, subprocess, json, random

src_dir = os.environ['JANEWAY_SRC']
c_file = os.path.join(src_dir, 'median.c')
if not os.path.isfile(c_file):
    raise FileNotFoundError(c_file)

subprocess.run(['gcc', '-O2', '-o', 'median', c_file], check=True)

LO, HI = -1073741823, 1073741823
rng = random.Random(7)

for trial in range(80):
    n = rng.choice([2, 3, 15, 16, 17, 32, 33])
    base = [rng.choice([LO, HI, 0, -1, 1, rng.randint(LO, HI)]) for _ in range(n)]
    p1 = base[:]
    p2 = base[:]
    rng.shuffle(p1)
    rng.shuffle(p2)
    s1 = ' '.join(f'+00{x}' if x >= 0 and i % 3 == 0 else ('-0' if x == 0 else str(x)) for i, x in enumerate(p1))
    ws = [' ', '\t', '\n', '\r', '\x0b', '\x0c']
    s2 = ''.join(str(x) + ws[i % len(ws)] for i, x in enumerate(p2))
    r1 = subprocess.run(['./median'], input=s1.encode(), capture_output=True)
    r2 = subprocess.run(['./median'], input=s2.encode(), capture_output=True)
    if r1.stdout != r2.stdout or r1.returncode != 0 or r2.returncode != 0:
        print(json.dumps({'verdict': 'fail', 'witness': {'s1': s1[:80], 's2': s2[:80], 'out1': r1.stdout.decode('latin1'), 'out2': r2.stdout.decode('latin1')}}))
        raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'trials': 80}}))
