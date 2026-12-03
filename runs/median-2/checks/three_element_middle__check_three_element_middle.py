import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
triples = [
    (-2**31, -1, 0),
    (0, 0, 0),
    (-5, 0, 5),
    (1, 2, 3),
    (-2**31 + 1, 0, 0),
    (0, 100, 2**31 - 1),
    (-1073741824, 0, 1073741823),
]
for _ in range(220):
    vals = sorted(rng.randint(-2**30, 2**30 - 1) for _ in range(3))
    triples.append(tuple(vals))
for x0, x1, x2 in triples:
    s = f"{x0} {x1} {x2}"
    res = subprocess.run(["./prog"], input=s.encode("utf-8"), capture_output=True)
    out = res.stdout.decode("utf-8", "replace")
    if out != f"{x1}\n":
        print(json.dumps({"verdict": "fail", "witness": {"triple": [x0, x1, x2], "stdout": out, "expected": f"{x1}\n"}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(triples)}))
