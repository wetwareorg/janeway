import json, os, random, subprocess, sys
SRC = os.environ['JANEWAY_SRC']
subprocess.run(['gcc', '-std=c17', '-O0', '-g', '-o', 'prog', os.path.join(SRC, 'median.c')], check=True)
rng = random.Random(0)
cases = [(0, 2), (7, 3), (-5, 4), (2**30, 2), (2000000000, 2), (2**31 - 1, 2), (-2**31, 2), (-1500000000, 4)]
for _ in range(200):
    cases.append((rng.randint(-2**31, 2**31 - 1), rng.randint(1, 20)))
for v, k in cases:
    s = ' '.join([str(v)] * k)
    p = subprocess.run(['./prog'], input=s, text=True, capture_output=True)
    if p.returncode != 0 or p.stdout != f'{v}\n':
        print(json.dumps({'verdict': 'fail', 'witness': {'input': s, 'want': v, 'stdout': p.stdout}})); sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': len(cases)}))
