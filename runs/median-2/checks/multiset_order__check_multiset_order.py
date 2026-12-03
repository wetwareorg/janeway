import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
multisets = [[], [0], [1, 2], [-10, 0, 10], [1, 2, 3, 4], [-100, -50, 20, 99], list(range(17)), [-5, -5, 10, 10, 20]]
for _ in range(200):
    k = rng.randint(2, 35)
    multisets.append([rng.randint(-10**9, 10**9) for _ in range(k)])
for ms in multisets:
    p1 = list(ms)
    p2 = list(reversed(ms))
    rng.shuffle(p1)
    s1 = " ".join(map(str, p1))
    s2 = "\n".join(map(str, p2))
    r1 = subprocess.run(["./prog"], input=s1.encode("utf-8"), capture_output=True)
    r2 = subprocess.run(["./prog"], input=s2.encode("utf-8"), capture_output=True)
    if ms:
        sm = sorted(ms)
        n = len(sm)
        exp = f"{sm[n//2]}\n" if n % 2 else f"{int((sm[n//2 - 1] + sm[n//2]) / 2)}\n"
    else:
        exp = ""
    o1, o2 = r1.stdout.decode("utf-8", "replace"), r2.stdout.decode("utf-8", "replace")
    if o1 != o2 or o1 != exp:
        print(json.dumps({"verdict": "fail", "witness": {"s1": s1, "s2": s2, "o1": o1, "o2": o2, "exp": exp}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(multisets)}))
