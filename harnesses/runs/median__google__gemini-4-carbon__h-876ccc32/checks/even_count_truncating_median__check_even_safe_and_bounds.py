import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
cases = [[0, -1], [-2, -1], [1, 2], [-1073741824, 1073741823], [1073741823, 1073741824], [-1073741824, -1073741824]]
for _ in range(200):
    n = rng.choice([2, 4, 6, 16, 18, 34])
    lo = rng.randint(-10**9, 0)
    arr = [rng.randint(lo, lo + 10**9) for _ in range(n)]
    cases.append(arr)
for arr in cases:
    s = " ".join(map(str, arr))
    p = subprocess.run(["./prog"], input=s.encode(), capture_output=True)
    sa = sorted(arr)
    sm = sa[len(sa)//2 - 1] + sa[len(sa)//2]
    med = int(sm / 2) if sm >= 0 else -((-sm) // 2)
    if p.stdout != f"{med}\n".encode() or p.stderr != b"" or p.returncode != 0:
        print(json.dumps({"verdict": "fail", "witness": {"input": arr, "expected": med, "got": p.stdout.decode("utf-8", "replace")}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))