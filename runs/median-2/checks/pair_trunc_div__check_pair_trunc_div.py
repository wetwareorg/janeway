import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
def tdiv2(s):
    return -(abs(s) // 2) if s < 0 else s // 2
pairs = [
    (0, 0), (1, 2), (-1, 0), (-4, -1), (-3, -2), (-1, 2), (1, -2),
    (-1000000, -999999), (1000000, 999999), (-1000000, 1000000)
] + [(rng.randint(-1000000, 1000000), rng.randint(-1000000, 1000000)) for _ in range(220)]
for a, b in pairs:
    p = subprocess.run(["./prog"], input=f"{a} {b}".encode(), capture_output=True)
    exp = f"{tdiv2(a + b)}\n"
    got = p.stdout.decode("utf-8", "replace")
    if p.returncode != 0 or got != exp:
        print(json.dumps({"verdict": "fail", "witness": {"pair": [a, b], "got": got, "exp": exp}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(pairs)}))
