import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
cases = []
for v in [-2**31, 2**31 - 1, -2**30 - 1, 2**30, 0, -1, 1]:
    for n in [1, 3, 15, 17, 33]:
        cases.append((v, n))
for v in [-2**30, 2**30 - 1, 0, -1, 1, -123456789, 123456789]:
    for n in [2, 4, 16, 18, 34]:
        cases.append((v, n))
for _ in range(200):
    n = rng.randint(1, 40)
    v = rng.randint(-2**31, 2**31 - 1) if n % 2 == 1 else rng.randint(-2**30, 2**30 - 1)
    cases.append((v, n))
for v, n in cases:
    p = subprocess.run(["./prog"], input=(" ".join([str(v)] * n) + "\n"), text=True, capture_output=True)
    if p.returncode != 0 or p.stdout.strip() != str(v):
        print(json.dumps({"verdict": "fail", "witness": {"v": v, "n": n, "rc": p.returncode, "out": p.stdout}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
