import itertools, json, os, random, subprocess, sys
SRC = os.environ['JANEWAY_SRC']
subprocess.run(['gcc', '-std=c17', '-O0', '-g', '-o', 'prog', os.path.join(SRC, 'median.c')], check=True)
rng = random.Random(0)
lists = [[1, 2], [-3, 0], [2, 4], [1, 2, 10, 20], [-2**31, 2**31 - 1]]
lists.extend(list(p) for p in itertools.permutations([-1500000000, 0, 10, 1500000000]))
while len(lists) < 230:
    k = 2 * rng.randint(1, 12)
    xs = [rng.randint(-2**31, 2**31 - 1) for _ in range(k)]
    ys = sorted(xs); sm = ys[k // 2 - 1] + ys[k // 2]
    if -2**31 <= sm < 2**31: lists.append(xs)
for xs in lists:
    s, ys = ' '.join(map(str, xs)), sorted(xs)
    sm = ys[len(ys) // 2 - 1] + ys[len(ys) // 2]
    want = -((-sm) // 2) if sm < 0 else sm // 2
    p = subprocess.run(['./prog'], input=s, text=True, capture_output=True)
    if p.returncode != 0 or p.stdout != f'{want}\n':
        print(json.dumps({'verdict': 'fail', 'witness': {'input': s, 'want': want, 'stdout': p.stdout}})); sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': len(lists)}))
