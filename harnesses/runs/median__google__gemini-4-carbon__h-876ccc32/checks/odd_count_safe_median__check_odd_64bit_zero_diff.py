import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
cases = [[3000000000, 3000000000, 3000000000], [-3000000000, -3000000000, -3000000000], [0], [-10**9, 0, 10**9]]
for _ in range(200):
    n = rng.choice([1, 3, 5, 17, 33])
    base = rng.randint(-10**9, 0)
    cases.append([rng.randint(base, base + 2**31 - 1) for _ in range(n)])
for arr in cases:
    s = " ".join(map(str, arr))
    p = subprocess.run(["./prog"], input=s.encode(), capture_output=True)
    expected = f"{sorted(arr)[len(arr)//2]}\n".encode()
    if p.stdout != expected or p.stderr != b"" or p.returncode != 0:
        print(json.dumps({"verdict": "fail", "witness": {"input": arr[:5], "expected": expected.decode(), "got": p.stdout.decode("utf-8", "replace"), "rc": p.returncode}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))