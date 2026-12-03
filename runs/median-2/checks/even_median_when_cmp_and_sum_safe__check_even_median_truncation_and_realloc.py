import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
cases = [[0, 1], [-1, 0], [-3, 0], [-2, -1], [-5, 2], [1073741823, 1073741824], [-1073741824, -1073741824]]
for _ in range(220):
    n = rng.choice([2, 4, 6, 16, 18, 32, 34, 64])
    lo = rng.randint(-10**9, 5 * 10**8)
    hi = lo + rng.randint(0, 10**9)
    cases.append([rng.randint(lo, hi) for _ in range(n)])
for arr in cases:
    p = subprocess.run(["./prog"], input=" ".join(map(str, arr)) + "\n", text=True, capture_output=True)
    s = sorted(arr)
    sm = s[len(s) // 2 - 1] + s[len(s) // 2]
    exp = int(sm / 2) if sm >= 0 else -((-sm) // 2)
    if p.returncode != 0 or p.stdout.strip() != str(exp):
        print(json.dumps({"verdict": "fail", "witness": {"arr": arr, "exp": exp, "out": p.stdout, "rc": p.returncode}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
