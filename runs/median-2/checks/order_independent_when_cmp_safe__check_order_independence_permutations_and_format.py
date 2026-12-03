import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
base_sets = [[42], [-2147483648, -2147483647], [0, 2147483647], [1, 2000000000, 2000000000, 2000000001], [-2000000000, -2000000000, -1999999999, -1]]
for _ in range(210):
    n = rng.randint(1, 50)
    lo = rng.randint(-2**31, 2**30)
    hi = min(2**31 - 1, lo + 2**31 - 1)
    base_sets.append([rng.randint(lo, hi) for _ in range(n)])
for arr in base_sets:
    a1, a2 = list(arr), list(arr)
    rng.shuffle(a1); rng.shuffle(a2)
    s1 = " ".join(f"+{x}" if x >= 0 and i % 3 == 0 else f"00{x}" if x >= 0 and i % 5 == 0 else str(x) for i, x in enumerate(a1)) + "\n"
    s2 = "\t\n".join(map(str, a2)) + " stop\n"
    p1 = subprocess.run(["./prog"], input=s1, text=True, capture_output=True)
    p2 = subprocess.run(["./prog"], input=s2, text=True, capture_output=True)
    if p1.returncode != 0 or p2.returncode != 0 or p1.stdout.strip() != p2.stdout.strip():
        print(json.dumps({"verdict": "fail", "witness": {"s1": s1, "s2": s2, "o1": p1.stdout, "o2": p2.stdout}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(base_sets)}))
