import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
triples = [
    (-1000000, 0, 1000000), (-1, 0, 1), (-1000000, -999999, 1000000),
    (5, 5, -5), (0, 0, 0), (-3, -2, -1)
] + [(rng.randint(-1000000, 1000000), rng.randint(-1000000, 1000000), rng.randint(-1000000, 1000000)) for _ in range(200)]
for a, b, c in triples:
    outs = []
    for x, y, z in ((a, b, c), (c, a, b), (b, c, a)):
        p = subprocess.run(["./prog"], input=f"{x} {y} {z}".encode(), capture_output=True, check=True)
        outs.append(p.stdout.decode())
    if not (outs[0] == outs[1] == outs[2]):
        print(json.dumps({"verdict": "fail", "witness": {"triple": [a, b, c], "outs": outs}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(triples)}))
