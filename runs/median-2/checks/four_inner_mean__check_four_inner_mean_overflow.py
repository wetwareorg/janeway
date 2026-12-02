import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
quads = [
    (-2**31, 0, 0, 2**31 - 1),
    (-2000000000, 0, 2, 2000000000),
    (-2000000000, -10, 20, 2000000000),
    (-2000000000, 100, 200, 2000000000),
    (-2000000000, -200, -100, 2000000000),
    (-2**31, -5, 5, 2**31 - 1),
    (-1500000000, 0, 1000000000, 1500000000),
    (-1500000000, -1000000000, 0, 1500000000),
    (1, 2, 3, 4),
    (-4, -3, -2, -1)
]
rng = random.Random(0)
while len(quads) < 250:
    q = sorted([rng.randint(-2**31, 2**31 - 1) for _ in range(4)])
    if -2**31 <= q[1] + q[2] <= 2**31 - 1:
        quads.append(tuple(q))
for x0, x1, x2, x3 in quads:
    exp = f"{int((x1 + x2) / 2)}\n"
    p = subprocess.run(["./prog"], input=f"{x0} {x1} {x2} {x3}".encode(), capture_output=True)
    if p.returncode != 0 or p.stdout.decode() != exp:
        print(json.dumps({"verdict": "fail", "witness": {"quad": [x0, x1, x2, x3], "out": p.stdout.decode(), "exp": exp}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(quads)}))
