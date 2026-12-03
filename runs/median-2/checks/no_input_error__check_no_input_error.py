import json, os, random, subprocess, sys
SRC = os.environ['JANEWAY_SRC']
subprocess.run(['gcc', '-std=c17', '-O0', '-g', '-o', 'prog', os.path.join(SRC, 'median.c')], check=True)
rng = random.Random(0)
alpha = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ_!@#$%^&*()[]{}<>?/\\|~`.,:;☃①€'
cases = ['', ' ', '\t\n\r\x0b\x0c', 'foo', '+', '-', '+abc', '-xyz', '.', '☃', '①']
for _ in range(200):
    cases.append(''.join(rng.choice(alpha + ' \t\n') for _ in range(rng.randint(0, 25))))
for s in cases:
    p = subprocess.run(['./prog'], input=s, text=True, capture_output=True)
    if p.stdout != '' or p.stderr != 'median: no input\n' or p.returncode != 1:
        print(json.dumps({'verdict': 'fail', 'witness': {'input': s, 'stdout': p.stdout, 'stderr': p.stderr, 'rc': p.returncode}})); sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': len(cases)}))
