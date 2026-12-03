import itertools, json, os, random, subprocess, sys
SRC = os.environ['JANEWAY_SRC']
subprocess.run(['gcc', '-std=c17', '-O0', '-g', '-o', 'prog', os.path.join(SRC, 'median.c')], check=True)
rng = random.Random(0)
pairs = [('1 10 20', '20 1 10'), ('1 2 10 20', '20 10 2 1')]
perms = [' '.join(map(str, p)) for p in itertools.permutations([-1500000000, 0, 1500000000])]
for a in perms:
    for b in perms:
        pairs.append((a, b))
for _ in range(200):
    xs = [rng.randint(-10**8, 10**8) for _ in range(rng.randint(1, 20))]
    ys = xs[:]; rng.shuffle(ys)
    pairs.append((' '.join(map(str, xs)), ' '.join(map(str, ys))))
for s0, s1 in pairs:
    p0 = subprocess.run(['./prog'], input=s0, text=True, capture_output=True)
    p1 = subprocess.run(['./prog'], input=s1, text=True, capture_output=True)
    if p0.returncode != 0 or p1.returncode != 0 or p0.stdout != p1.stdout:
        print(json.dumps({'verdict': 'fail', 'witness': {'x0': s0, 'x1': s1, 'out0': p0.stdout, 'out1': p1.stdout}})); sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': len(pairs)}))
