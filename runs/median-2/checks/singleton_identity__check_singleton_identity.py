import json, os, random, subprocess, sys
SRC = os.environ['JANEWAY_SRC']
subprocess.run(['gcc', '-std=c17', '-O0', '-g', '-o', 'prog', os.path.join(SRC, 'median.c')], check=True)
rng = random.Random(0)
cases = [('0', 0), ('-0', 0), ('+42', 42), ('-2147483648', -2**31), ('2147483647', 2**31 - 1), ('99abc', 99), ('5 ☃ 9', 5)]
for _ in range(200):
    v = rng.randint(-2**31, 2**31 - 1)
    cases.append((f'  {v}' + rng.choice(['', '  \n', ' xyz 123', '☃', ' +']), v))
for s, want in cases:
    p = subprocess.run(['./prog'], input=s, text=True, capture_output=True)
    if p.returncode != 0 or p.stdout != f'{want}\n':
        print(json.dumps({'verdict': 'fail', 'witness': {'input': s, 'want': want, 'stdout': p.stdout}})); sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': len(cases)}))
