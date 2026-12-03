import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
multisets = [
    [2147483647, -2147483648, 0],
    [2000000000, -2000000000, 1000000000, -1000000000, 0],
    [2000000000, -2000000000, 500000000, 0, -500000000, 100, -100],
    [1, 2, 3, 4],
    [-4, -1, 7, 2]
]
for _ in range(200):
    k = rng.randint(2, 40)
    multisets.append([rng.randint(-10**9, 10**9) for _ in range(k)])
for base in multisets:
    perm1 = list(base)
    perm2 = list(reversed(base))
    perm3 = list(base)
    rng.shuffle(perm3)
    outs = []
    for arr in (perm1, perm2, perm3):
        s = " ".join(map(str, arr)) + "\n"
        p = subprocess.run(["./prog"], input=s.encode("utf-8"), capture_output=True)
        outs.append((arr, p.stdout.decode("utf-8", "replace")))
    if not (outs[0][1] == outs[1][1] == outs[2][1]):
        print(json.dumps({"verdict": "fail", "witness": {"a": outs[0], "b": outs[1], "c": outs[2]}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(multisets)}))
