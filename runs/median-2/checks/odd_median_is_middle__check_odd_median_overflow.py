import itertools, json, os, random, subprocess, sys
SRC = os.environ['JANEWAY_SRC']
subprocess.run(['gcc', '-std=c17', '-O0', '-g', '-o', 'prog', os.path.join(SRC, 'median.c')], check=True)
rng = random.Random(0)
lists = [[0], [-2**31], [2**31 - 1], [1, 10, 20], [10, 1, 20], [1, 2, 3, 4, 5]]
lists.extend(list(p) for p in itertools.permutations([-1500000000, 0, 1500000000]))
lists.extend(list(p) for p in itertools.permutations([-2**31, 0, 2**31 - 1]))
for _ in range(200):
    k = 2 * rng.randint(0, 12) + 1
    lists.append([rng.randint(-2**31, 2**31 - 1) for _ in range(k)])
for xs in lists:
    s, want = ' '.join(map(str, xs)), sorted(xs)[len(xs) // 2]
    p = subprocess.run(['./prog'], input=s, text=True, capture_output=True)
    if p.returncode != 0 or p.stdout != f'{want}\n':
        print(json.dumps({'verdict': 'fail', 'witness': {'input': s, 'want': want, 'stdout': p.stdout}})); sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': len(lists)}))
