import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
triples = [
    (-1000000, 0, 1000000), (1000000, -1000000, 0), (-1, -2, -3),
    (0, 0, 1), (-1, 0, 0), (-1000000, -1000000, 1000000)
] + [(rng.randint(-1000000, 1000000), rng.randint(-1000000, 1000000), rng.randint(-1000000, 1000000)) for _ in range(220)]
for a, b, c in triples:
    p = subprocess.run(["./prog"], input=f"{a} {b} {c}".encode(), capture_output=True)
    exp = f"{sorted([a, b, c])[1]}\n"
    got = p.stdout.decode("utf-8", "replace")
    if p.returncode != 0 or got != exp:
        print(json.dumps({"verdict": "fail", "witness": {"triple": [a, b, c], "got": got, "exp": exp}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(triples)}))
