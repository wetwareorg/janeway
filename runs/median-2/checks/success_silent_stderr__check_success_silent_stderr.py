import json, os, random, subprocess, sys
SRC = os.environ['JANEWAY_SRC']
subprocess.run(['gcc', '-std=c17', '-O0', '-g', '-o', 'prog', os.path.join(SRC, 'median.c')], check=True)
rng = random.Random(0)
cases = ['0', '-0', '+0', '-2147483648', '2147483647', '1 2', '42abc', '7 ☃', ' '.join(str(i) for i in range(25))]
for _ in range(200):
    vals = [str(rng.randint(-2**31, 2**31 - 1)) for _ in range(rng.randint(1, 25))]
    cases.append(' '.join(vals) + rng.choice(['', ' foo', ' ☃', 'abc', '\n']))
for s in cases:
    p = subprocess.run(['./prog'], input=s, text=True, capture_output=True)
    if p.returncode != 0 or p.stderr != '':
        print(json.dumps({'verdict': 'fail', 'witness': {'input': s, 'stderr': p.stderr, 'rc': p.returncode}})); sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': len(cases)}))
