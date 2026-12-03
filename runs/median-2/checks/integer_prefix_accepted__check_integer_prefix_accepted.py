import json, os, random, subprocess, sys
SRC = os.environ['JANEWAY_SRC']
subprocess.run(['gcc', '-std=c17', '-O0', '-g', '-o', 'prog', os.path.join(SRC, 'median.c')], check=True)
rng = random.Random(0)
cases = [('42abc', 42), ('-7xyz', -7), ('0.5', 0), ('-2147483648foo', -2**31), ('2147483647!', 2**31 - 1), ('9☃', 9)]
for _ in range(200):
    v = rng.randint(-2**31, 2**31 - 1)
    suf = rng.choice(['a', 'xyz', '.99', '!@#', '☃', '_123'])
    cases.append((f'{v}{suf}', v))
for s, want in cases:
    p = subprocess.run(['./prog'], input=s, text=True, capture_output=True)
    if p.returncode != 0 or p.stdout != f'{want}\n':
        print(json.dumps({'verdict': 'fail', 'witness': {'input': s, 'want': want, 'stdout': p.stdout, 'rc': p.returncode}})); sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': len(cases)}))
