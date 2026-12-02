import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
cases = [
    [0], [1], [-1], [-1000000000], [1000000000],
    [-1000000000, 0, 1000000000],
    [1000000000, -1000000000, 1000000000],
    [1000000000, -1000000000, -1000000000],
    list(range(17, 0, -1)),
    list(range(-16, 17, 2))
]
for _ in range(220):
    k = rng.choice([1, 3, 5, 15, 17, 33, 65])
    cases.append([rng.randint(-1000000000, 1000000000) for _ in range(k)])
for arr in cases:
    inp = " ".join(map(str, arr))
    p = subprocess.run(["./prog"], input=inp.encode(), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    out = p.stdout.decode("utf-8", "replace")
    exp = f"{sorted(arr)[len(arr) // 2]}\n"
    if p.returncode != 0 or out != exp:
        print(json.dumps({"verdict": "fail", "witness": {"arr": arr[:20], "out": out, "exp": exp}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
