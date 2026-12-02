import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
cases = [
    [1, 2], [-1, 0], [-3, -2], [-5, 2], [1000000000, 1000000000],
    [-1000000000, -1000000000], [-1000000000, 999999999],
    [1000000000, -999999999], list(range(18, 0, -1)), list(range(-17, 19, 2))
]
for _ in range(220):
    k = rng.choice([2, 4, 6, 16, 18, 34, 64])
    cases.append([rng.randint(-1000000000, 1000000000) for _ in range(k)])
for arr in cases:
    inp = " ".join(map(str, arr))
    p = subprocess.run(["./prog"], input=inp.encode(), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    out = p.stdout.decode("utf-8", "replace")
    s = sorted(arr)
    m = int((s[len(s) // 2 - 1] + s[len(s) // 2]) / 2)
    exp = f"{m}\n"
    if p.returncode != 0 or out != exp:
        print(json.dumps({"verdict": "fail", "witness": {"arr": arr[:20], "out": out, "exp": exp}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
