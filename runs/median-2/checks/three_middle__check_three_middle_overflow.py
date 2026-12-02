import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
triples = [
    (-2**31, 0, 2**31 - 1),
    (-2000000000, 0, 2000000000),
    (-2000000000, -1000000000, 2000000000),
    (-2000000000, 1000000000, 2000000000),
    (-2**31, -2**31, 2**31 - 1),
    (-2**31, 2**31 - 1, 2**31 - 1),
    (-1500000000, 1000000000, 1500000000),
    (-1500000000, -1000000000, 1500000000),
    (0, 0, 0),
    (1, 2, 3)
]
rng = random.Random(0)
for _ in range(250):
    t = sorted([rng.randint(-2**31, 2**31 - 1) for _ in range(3)])
    triples.append(tuple(t))
for x0, x1, x2 in triples:
    p = subprocess.run(["./prog"], input=f"{x0} {x1} {x2}".encode(), capture_output=True)
    if p.returncode != 0 or p.stdout.decode() != f"{x1}\n":
        print(json.dumps({"verdict": "fail", "witness": {"triple": [x0, x1, x2], "out": p.stdout.decode(), "rc": p.returncode}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(triples)}))
