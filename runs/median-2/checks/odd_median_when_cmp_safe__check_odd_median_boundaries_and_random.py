import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
cases = [[0], [-1], [2147483647], [-2147483648], [0, 2147483647, 1], [-2147483648, -1, 0], [-500000000, 0, 500000000, -1, 2]]
for i in range(210):
    n = rng.choice([1, 3, 5, 15, 17, 31, 33, 65])
    lo = rng.randint(-2**31, 2**30)
    hi = min(2**31 - 1, lo + 2**31 - 1)
    cases.append([rng.randint(lo, hi) for _ in range(n)])
for arr in cases:
    inp = " ".join(map(str, arr)) + (" \nend" if rng.random() < 0.2 else "\n")
    p = subprocess.run(["./prog"], input=inp, text=True, capture_output=True)
    exp = sorted(arr)[len(arr) // 2]
    if p.returncode != 0 or p.stdout.strip() != str(exp):
        print(json.dumps({"verdict": "fail", "witness": {"arr": arr, "rc": p.returncode, "out": p.stdout}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
