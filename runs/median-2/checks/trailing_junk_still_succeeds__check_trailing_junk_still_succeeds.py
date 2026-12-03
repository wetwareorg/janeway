import json, os, random, subprocess, sys
SRC = os.environ['JANEWAY_SRC']
subprocess.run(['gcc', '-std=c17', '-O0', '-g', '-o', 'prog', os.path.join(SRC, 'median.c')], check=True)
rng = random.Random(0)
junks = [' x 9', 'abc', ' + ', ' -xyz', ' ☃ 100', ' .5', ' !@#']
cases = ['5 x 9', '42abc', '-2147483648 foo', '2147483647 +bar', '0 -']
for _ in range(200):
    vals = [str(rng.randint(-2**31, 2**31 - 1)) for _ in range(rng.randint(1, 25))]
    cases.append(' '.join(vals) + rng.choice(junks))
for s in cases:
    p = subprocess.run(['./prog'], input=s, text=True, capture_output=True)
    if p.returncode != 0:
        print(json.dumps({'verdict': 'fail', 'witness': {'input': s, 'rc': p.returncode, 'stderr': p.stderr}})); sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': len(cases)}))
