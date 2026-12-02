import os, subprocess, json, random

src = os.path.join(os.environ['JANEWAY_SRC'], 'median.c')
assert os.path.isfile(src)
subprocess.run(['gcc', '-std=c17', '-O0', '-g', src, '-o', './median'], check=True)

rng = random.Random(303)
for length in [2, 3, 4, 5, 16, 17, 33]:
    base = [rng.randint(-1000000, 1000000) for _ in range(length)]
    p0 = subprocess.run(['./median'], input=' '.join(map(str, base)).encode(), capture_output=True, timeout=5)
    # check against mutant m5 / m13 by also verifying value makes sense? No, claim is purely relational.
    # Wait: under m13, two permutations still have same sorted xs, so stdout(x0)==stdout(x1) holds under m13!
    # Under m3 (return x + y), qsort comparator is non-transitive/non-antisymmetric, so permutations DO differ!
    for perm in [sorted(base), sorted(base, reverse=True)] + [rng.sample(base, length) for _ in range(6)]:
        p1 = subprocess.run(['./median'], input=' '.join(map(str, perm)).encode(), capture_output=True, timeout=5)
        if p0.stdout != p1.stdout or p0.returncode != p1.returncode:
            print(json.dumps({'verdict': 'fail', 'witness': {'base': base[:8], 'perm': perm[:8], 'out0': p0.stdout.decode('utf-8', 'replace'), 'out1': p1.stdout.decode('utf-8', 'replace')}}))
            raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'lengths': 7}}))
