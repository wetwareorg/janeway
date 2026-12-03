import itertools, json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
multisets = [
    [2000000000, -2000000000, 0],
    [2147483647, -2147483648, 0, 1, -1],
    [1, 2, 3],
    [10, 20, 30, 40],
]
for _ in range(200):
    multisets.append([rng.randint(-2**31, 2**31 - 1) for _ in range(rng.randint(2, 15))])
tried = 0
for ms in multisets:
    perms = list(itertools.permutations(ms)) if len(ms) <= 4 else [ms, rng.sample(ms, len(ms)), list(reversed(ms))]
    seen = None
    for perm in perms:
        tried += 1
        s = " ".join(map(str, perm))
        p = subprocess.run(["./prog"], input=s.encode(), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        res = (p.stdout.decode("utf-8", errors="replace"), p.returncode)
        if seen is None:
            seen = (s, res)
        elif res != seen[1]:
            print(json.dumps({"verdict": "fail", "witness": {"in0": seen[0], "res0": seen[1], "in1": s, "res1": res}}))
            raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": tried}))
